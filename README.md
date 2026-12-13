# Swamp

A warm dark VS Code theme for C/C++ and embedded development.
**Darcula**-style syntax colors (as in CLion), an earthy interface with real depth,
and a restrained-fantasy file icon theme.

![Presets](images/presets.png)

## Background presets

Syntax colors are the same in every preset; only the background, panels and accent change.

| Theme | Mood |
|---|---|
| **Swamp** | Peat Night: warm near-black, code glows like embers |
| **Swamp · Bog Oak** | Reddish stained wood, like an old library |
| **Swamp · Old Wine** | Deep burgundy-brown, like a leather binding |
| **Swamp · Khaki** | Coffee-and-cream editor with light khaki panels |
| **Swamp · Forest Dusk** | Dark moss and pine |
| **Swamp · Storm Slate** | Cool stone under warm code |
| **Swamp · Obsidian** | Strict black with gold accents |

## Icons: Swamp Icons

![Icons](images/icons.png)

Medallions for sources, scrolls for headers, an anvil for build files,
a rune stone for assembly, a branching rune for git files, a fox for GitLab CI,
a key for YAML, a cog for TOML, a ledger for CSV. Folders are tomes; standard
STM32 project folders (`Core`, `Inc`, `Src`, `Drivers`, `build`…) get their own colors.

## Installation

Download the `.vsix` from [Releases](https://github.com/tveranjabka/swamp-theme/releases), then either:

- In VS Code: **Extensions** (`Ctrl+Shift+X`) → **⋯** → **Install from VSIX...**
- Or from a terminal:
  ```
  code --install-extension swamp-theme-3.0.0.vsix
  ```

Then turn on both parts. VS Code does not switch an icon theme on by itself:

- `Ctrl+Shift+P` → **Preferences: Color Theme** → any **Swamp**
- `Ctrl+Shift+P` → **Preferences: File Icon Theme** → **Swamp Icons**

Open `samples/demo.cpp` to check the colors.

## Recommended settings

```jsonc
// Color Explorer files by git status, not by IntelliSense errors
"problems.decorations.enabled": false,
// Needed to tell globals, fields, template parameters and macros apart (on by default)
"editor.semanticHighlighting.enabled": true
```

Semantic colors come from the **Microsoft C/C++** or **clangd** extension.

## Syntax palette

| Token | Color |
|---|---|
| Plain text, operators | `#E6DCB0` |
| Keywords, `true` / `false` | `#CC7832` |
| Numbers | `#FE8019` |
| `,` and `;` | `#6897BB` |
| Functions | `#FFC66D` |
| Types, classes, structs, enums | `#FABD2F` |
| Variables, fields, parameters | `#EDE5CF` (globals and statics in *italic*) |
| `typename` / template parameters | `#F5B97F` / `#E8913A` |
| Macros, enumerators, `constexpr` constants | `#BEF28A` |
| Preprocessor, attributes | `#908B25` |
| Namespaces | `#B5B6E3` |
| Strings | `#6A8759` |
| Comments / doc comments | `#7F8A6E` / `#8FA070` *italic* |

Git in Explorer: modified `#D8A657`, added `#A9B665`, untracked `#89B482`, deleted `#EA6962`.

## Customizing

The base theme is `themes/swamp-color-theme.json`; edit syntax colors there.
Every other preset is generated from it, so rebuild them and the package after a change:

```
python3 tools/presets.py         # regenerate presets
python3 tools/render_preview.py  # optional: refresh images/presets.png
npx @vscode/vsce package
```

The `decor/` folder holds optional ornaments (rune strip, astrolabe watermark)
for the Custom CSS and JS Loader extension; they do not work with the snap build of VS Code.

## License

[MIT](LICENSE)
