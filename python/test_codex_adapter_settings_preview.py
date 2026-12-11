"""SP-110: thread settings keep effort and serviceTier in the raw-event preview."""

from copilot.codex_adapter.server import (
    SEMANTIC_PREVIEW_MAX_ITEMS,
    SETTINGS_METHODS,
    SETTINGS_PREVIEW_MAX_ITEMS,
    _preview_fields,
)

# Codex 0.161 ThreadSettings carries 14 fields; effort and serviceTier come late.
SETTINGS = {
    "model": "gpt-5.6-sol", "modelProvider": "openai", "cwd": "/sim/work",
    "approvalPolicy": "never", "sandboxPolicy": "workspace-write", "summary": "auto",
    "personality": None, "collaborationMode": None, "baseInstructions": None,
    "developerInstructions": None, "apiKey": "sk-simulated-secret-value-0000000000",
    "outputSchema": None, "effort": "high", "serviceTier": "fast",
}
PARAMS = {"threadId": "sim-thread", "threadSettings": SETTINGS}


def test_settings_preview_keeps_every_field_and_still_redacts():
    preview = _preview_fields("params", PARAMS, max_items=SETTINGS_PREVIEW_MAX_ITEMS)
    settings = preview["paramsPreview"]["threadSettings"]
    assert settings["effort"] == "high"
    assert settings["serviceTier"] == "fast"
    assert "..." not in settings
    assert settings["apiKey"] == "[redacted]"
    assert preview["paramsPreviewRedacted"] is True
    assert preview["paramsPreviewTruncated"] is False
    assert "thread/settings/updated" in SETTINGS_METHODS


def test_other_events_keep_the_default_cap():
    preview = _preview_fields("params", PARAMS)
    settings = preview["paramsPreview"]["threadSettings"]
    assert "effort" not in settings
    assert settings["..."] == f"{len(SETTINGS) - SEMANTIC_PREVIEW_MAX_ITEMS} more keys"
    assert preview["paramsPreviewTruncated"] is True
