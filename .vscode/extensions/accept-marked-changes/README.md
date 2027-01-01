# Accept Marked Changes

Accepts inline changes with **Ctrl+Alt+Y** (command: *Accept Marked Change (YYY)*).

| In the text | After accepting |
|---|---|
| `(YYY) *old* **new**` | `new` |
| `(YYY) **new**` | `new` |
| `(YYY) *old*` | removed |
| `(YYY) new text` | `new text` |

- Cursor in a change: accepts it. With a selection: accepts all changes that it touches.
- Cursor elsewhere: jumps to the next change in the file or cell. Press again to accept it.
- Notebook cell selected, but not in edit mode: accepts all changes in the selected cells.

## Install

Download the `.vsix` file from the [latest release](https://github.com/febse/accept-marked-changes/releases/latest) and run

```bash
code --install-extension accept-marked-changes-0.1.0.vsix
```

The extension is not on the VS Code Marketplace. To recommend it in a course repository, copy `package.json`, `extension.js`, `parse.js` and `README.md` to `.vscode/extensions/accept-marked-changes/` in that repository. VS Code then lists it under the recommended extensions of the workspace.

## Development

```bash
npm test
npm run package
```
