# ComfyUI Config Presets

### what is this?

Custom nodes for ComfyUI that allow saving and using presets for different models. This is similar to [Config Presets](https://github.com/Zyin055/Config-Presets) extention and prompot styles in A1111/Forge.  

<img width="1185" height="476" alt="Screenshot 2026-06-09 215028" src="https://github.com/user-attachments/assets/2ad8ccb6-9e4c-41b8-b8ee-cdebc32e223b" />
<img width="969" height="694" alt="Screenshot 2026-06-09 214942" src="https://github.com/user-attachments/assets/b5c6782e-8ee4-4cb5-b3c5-7eb0a38d7dc1" />

### Nodes

- **Preset Prompt Loader 🗂️:** Allows selecting presets for positive and negative prompts. The text from the presets will be combined with your own prompt. It acts like prompt styles in A1111/Forge.  
- **Preset Prompt Saver 💾:** Allows saving prompt presets to the json file for later use.  
- **Preset Settings Loader ⚙️:** Allows selecting generation presets for resolution, steps, cfg, ...
- **Preset Settings Saver 📝:** Allows saving generation presets to the json file for later use.

### Installation

install with ComfyUI Manager or just clone this repository to your custom_nodes folder.

### How to use

- Preset Loaders are pretty much straightforwad. just select a preset and connect the outputs.
  
- Preset Savers must be used standalone. just set the values and click on "execute" button (blue button in image below).
- You must refresh the page to see the new presets in prompt loader node.
- If you add {prompt} anywhere in the text for prompt saver, it will be replaced with your input prompt when you use it later. If you don't add it, your input prompt will be simply added to the end of the preset text with a space.
- You can manually edit the json files in `\ComfyUI\custom_nodes\ComfyUI-Config-Presets` to add/edit/remove the presets.
  
<img width="710" height="569" alt="Screenshot 2026-06-09 214718" src="https://github.com/user-attachments/assets/0865b3c9-3780-41cb-bb1d-f4be6b52f9b8" />

