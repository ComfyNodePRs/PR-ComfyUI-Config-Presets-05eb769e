from .nodes import (
    PresetPromptLoader,
    PresetPromptSaver,
    PresetSettingsLoader,
    PresetSettingsSaver,
)

NODE_CLASS_MAPPINGS = {
    "PresetPromptLoaderNode": PresetPromptLoader,
    "PresetPromptSaverNode": PresetPromptSaver,
    "PresetSettingsLoaderNode": PresetSettingsLoader,
    "PresetSettingsSaverNode": PresetSettingsSaver,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PresetPromptLoaderNode": "Preset Prompt Loader 🗂️",
    "PresetPromptSaverNode": "Preset Prompt Saver 💾",
    "PresetSettingsLoaderNode": "Preset Settings Loader ⚙️",
    "PresetSettingsSaverNode": "Preset Settings Saver 📝",
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]
