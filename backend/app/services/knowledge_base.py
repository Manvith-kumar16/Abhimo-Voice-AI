"""Lightweight standard-library knowledge base loader and validator."""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REQUIRED_FAQ_FIELDS = (
    "id",
    "category",
    "question",
    "alternative_questions",
    "answer",
    "source",
    "verification_status",
)
VALID_VERIFICATION_STATUSES = {"verified", "unverified"}

REQUIRED_SOURCE_FIELDS = (
    "id",
    "title",
    "url",
    "type",
    "retrieved_date",
    "access_status",
)
VALID_ACCESS_STATUSES = {"accessible", "restricted", "unavailable"}
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


@dataclass
class KnowledgeBaseReport:
    """Validation report and aggregate statistics for the knowledge base."""

    status: str
    documents_count: int = 0
    json_documents_count: int = 0
    faqs_count: int = 0
    verified_faqs_count: int = 0
    unverified_faqs_count: int = 0
    sources_count: int = 0
    missing_info_count: int = 0
    empty_documents: list[str] = field(default_factory=list)
    duplicate_faq_ids: list[str] = field(default_factory=list)
    duplicate_faq_questions: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)

    @property
    def is_valid(self) -> bool:
        return (
            not self.errors
            and not self.empty_documents
            and not self.duplicate_faq_ids
            and not self.duplicate_faq_questions
        )


def _normalize_text(value: str) -> str:
    return re.sub(r"\s+", " ", value.strip().lower())


def _load_json_file(path: Path, base_dir: Path, report: KnowledgeBaseReport) -> Any | None:
    rel = path.relative_to(base_dir).as_posix()
    try:
        raw = path.read_text(encoding="utf-8")
    except OSError as exc:
        report.errors.append(f"Failed to read JSON file '{rel}': {exc}")
        return None

    if not raw.strip():
        report.empty_documents.append(rel)
        report.errors.append(f"JSON document is empty: '{rel}'")
        return None

    try:
        return json.loads(raw)
    except json.JSONDecodeError as exc:
        report.errors.append(f"Invalid JSON in '{rel}': {exc}")
        return None


def _validate_sources(data: Any, report: KnowledgeBaseReport) -> set[str]:
    source_urls: set[str] = set()
    if not isinstance(data, dict) or not isinstance(data.get("sources"), list):
        report.errors.append("metadata/sources.json must contain a 'sources' list.")
        return source_urls

    seen_ids: set[str] = set()
    seen_urls: set[str] = set()
    sources = data["sources"]
    report.sources_count = len(sources)

    for idx, entry in enumerate(sources):
        label = f"sources[{idx}]"
        if not isinstance(entry, dict):
            report.errors.append(f"{label} must be an object.")
            continue

        for key in REQUIRED_SOURCE_FIELDS:
            val = entry.get(key)
            if not isinstance(val, str) or not val.strip():
                report.errors.append(f"{label} is missing non-empty string field '{key}'.")

        src_id = entry.get("id")
        if isinstance(src_id, str) and src_id.strip():
            if src_id in seen_ids:
                report.errors.append(f"Duplicate source id '{src_id}'.")
            seen_ids.add(src_id)

        url = entry.get("url")
        if isinstance(url, str) and url.strip():
            if not (url.startswith("http://") or url.startswith("https://")):
                report.errors.append(f"{label} has invalid URL scheme: '{url}'.")
            if url in seen_urls:
                report.errors.append(f"Duplicate source URL '{url}'.")
            seen_urls.add(url)
            source_urls.add(url)

        retrieved_date = entry.get("retrieved_date")
        if isinstance(retrieved_date, str) and retrieved_date.strip():
            if not DATE_PATTERN.match(retrieved_date.strip()):
                report.errors.append(
                    f"{label} has invalid retrieved_date format '{retrieved_date}' (expected YYYY-MM-DD)."
                )

        access_status = entry.get("access_status")
        if isinstance(access_status, str) and access_status.strip():
            if access_status not in VALID_ACCESS_STATUSES:
                report.errors.append(
                    f"{label} has invalid access_status '{access_status}'."
                )

    return source_urls


def _validate_faqs(data: Any, known_sources: set[str], report: KnowledgeBaseReport) -> None:
    if not isinstance(data, dict) or not isinstance(data.get("faqs"), list):
        report.errors.append("faqs/faqs.json must contain a 'faqs' list.")
        return

    seen_ids: set[str] = set()
    seen_questions: set[str] = set()
    faqs = data["faqs"]
    report.faqs_count = len(faqs)

    for idx, entry in enumerate(faqs):
        label = f"faqs[{idx}]"
        if not isinstance(entry, dict):
            report.errors.append(f"{label} must be an object.")
            continue

        for key in REQUIRED_FAQ_FIELDS:
            if key not in entry:
                report.errors.append(f"{label} is missing required field '{key}'.")

        for str_key in ("id", "category", "question", "answer", "source", "verification_status"):
            val = entry.get(str_key)
            if not isinstance(val, str) or not val.strip():
                report.errors.append(f"{label} field '{str_key}' must be a non-empty string.")

        alts = entry.get("alternative_questions")
        if not isinstance(alts, list) or not all(
            isinstance(item, str) and item.strip() for item in alts
        ):
            report.errors.append(
                f"{label} field 'alternative_questions' must be a list of non-empty strings."
            )

        faq_id = entry.get("id")
        if isinstance(faq_id, str) and faq_id.strip():
            norm_id = _normalize_text(faq_id)
            if norm_id in seen_ids:
                report.duplicate_faq_ids.append(faq_id)
            seen_ids.add(norm_id)

        question = entry.get("question")
        if isinstance(question, str) and question.strip():
            norm_q = _normalize_text(question)
            if norm_q in seen_questions:
                report.duplicate_faq_questions.append(question)
            seen_questions.add(norm_q)

        status = entry.get("verification_status")
        if isinstance(status, str) and status.strip():
            if status not in VALID_VERIFICATION_STATUSES:
                report.errors.append(
                    f"{label} has invalid verification_status '{status}'."
                )
            elif status == "verified":
                report.verified_faqs_count += 1
            else:
                report.unverified_faqs_count += 1

        source = entry.get("source")
        if (
            isinstance(status, str)
            and status == "verified"
            and isinstance(source, str)
            and source.strip()
            and known_sources
            and source not in known_sources
        ):
            report.errors.append(
                f"{label} is marked 'verified' but source '{source}' is not listed in metadata/sources.json."
            )


def load_and_validate_knowledge_base(base_dir: Path) -> KnowledgeBaseReport:
    """Load all Markdown and JSON documents and validate integrity without external deps."""
    report = KnowledgeBaseReport(status="error")

    if not base_dir.exists() or not base_dir.is_dir():
        report.errors.append("Knowledge base directory does not exist.")
        return report

    # 1. Load & check Markdown documents (excluding empty files)
    md_files = sorted(base_dir.rglob("*.md"))
    for md_path in md_files:
        rel = md_path.relative_to(base_dir).as_posix()
        try:
            content = md_path.read_text(encoding="utf-8")
        except OSError as exc:
            report.errors.append(f"Failed to read Markdown file '{rel}': {exc}")
            continue
        if not content.strip():
            report.empty_documents.append(rel)
            report.errors.append(f"Markdown document is empty: '{rel}'")
        report.documents_count += 1

    # 2. Load & validate all JSON files
    json_files = sorted(base_dir.rglob("*.json"))
    parsed_json: dict[str, Any] = {}
    for json_path in json_files:
        rel = json_path.relative_to(base_dir).as_posix()
        data = _load_json_file(json_path, base_dir, report)
        report.json_documents_count += 1
        if data is not None:
            parsed_json[rel] = data

    # 3. Validate sources metadata
    known_sources: set[str] = set()
    if "metadata/sources.json" not in parsed_json:
        report.errors.append("Required file 'metadata/sources.json' is missing or invalid.")
    else:
        known_sources = _validate_sources(parsed_json["metadata/sources.json"], report)

    # 4. Validate FAQs dataset
    if "faqs/faqs.json" not in parsed_json:
        report.errors.append("Required file 'faqs/faqs.json' is missing or invalid.")
    else:
        _validate_faqs(parsed_json["faqs/faqs.json"], known_sources, report)

    # 5. Count missing information records (optional check)
    missing_data = parsed_json.get("metadata/missing_information.json")
    if isinstance(missing_data, dict) and isinstance(missing_data.get("items"), list):
        report.missing_info_count = len(missing_data["items"])
    elif "metadata/missing_information.json" not in parsed_json:
        report.errors.append(
            "Required file 'metadata/missing_information.json' is missing or invalid."
        )

    report.status = "ok" if report.is_valid else "error"
    return report


def get_public_knowledge_status(base_dir: Path) -> dict[str, Any]:
    """Return read-only aggregate statistics without exposing raw docs or internal paths."""
    report = load_and_validate_knowledge_base(base_dir)
    return {
        "status": report.status,
        "documents_count": report.documents_count,
        "faqs_count": report.faqs_count,
        "verified_faqs_count": report.verified_faqs_count,
        "unverified_faqs_count": report.unverified_faqs_count,
        "sources_count": report.sources_count,
    }


if __name__ == "__main__":
    default_kb = Path(__file__).resolve().parents[3] / "knowledge_base"
    result = load_and_validate_knowledge_base(default_kb)
    print(
        json.dumps(
            {
                "status": result.status,
                "documents_count": result.documents_count,
                "json_documents_count": result.json_documents_count,
                "faqs_count": result.faqs_count,
                "verified_faqs_count": result.verified_faqs_count,
                "unverified_faqs_count": result.unverified_faqs_count,
                "sources_count": result.sources_count,
                "missing_info_count": result.missing_info_count,
                "empty_documents": result.empty_documents,
                "duplicate_faq_ids": result.duplicate_faq_ids,
                "duplicate_faq_questions": result.duplicate_faq_questions,
                "errors": result.errors,
            },
            indent=2,
        )
    )
