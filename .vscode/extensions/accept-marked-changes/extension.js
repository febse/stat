const vscode = require("vscode");
const { findChanges } = require("./parse");

const notify = (message) => vscode.window.setStatusBarMessage(message, 4000);
const count = (n) => `${n} change${n === 1 ? "" : "s"}`;

function addEdits(edit, document, changes) {
  for (const change of changes) {
    const range = new vscode.Range(document.positionAt(change.start), document.positionAt(change.end));
    edit.replace(document.uri, range, change.replacement);
  }
}

async function acceptInEditor(editor) {
  const { document } = editor;
  const changes = findChanges(document.getText());
  const selections = editor.selections.map((s) => [document.offsetAt(s.start), document.offsetAt(s.end)]);
  const accepted = changes.filter((change) =>
    selections.some(([from, to]) =>
      from === to ? change.start <= from && from <= change.reach : change.start < to && from < change.end
    )
  );

  if (accepted.length > 0) {
    const edit = new vscode.WorkspaceEdit();
    addEdits(edit, document, accepted);
    const applied = await vscode.workspace.applyEdit(edit);
    const left = changes.length - accepted.length;
    notify(applied ? `Accepted ${count(accepted.length)}, ${left} left here` : "The change could not be applied");
    return;
  }

  // The cursor is not in a change: go to the next one, so that it can be read before it is accepted.
  const cursor = document.offsetAt(editor.selection.active);
  const next = changes.find((change) => change.start > cursor) ?? changes[0];
  if (!next) {
    notify("No marked changes here");
    return;
  }
  const position = document.positionAt(next.start);
  editor.selection = new vscode.Selection(position, position);
  editor.revealRange(new vscode.Range(position, document.positionAt(next.end)), vscode.TextEditorRevealType.InCenterIfOutsideViewport);
  notify("Next change. Press the shortcut again to accept it");
}

async function acceptInCells(notebookEditor) {
  const edit = new vscode.WorkspaceEdit();
  let accepted = 0;
  for (const range of notebookEditor.selections) {
    for (const cell of notebookEditor.notebook.getCells(range)) {
      const changes = findChanges(cell.document.getText());
      addEdits(edit, cell.document, changes);
      accepted += changes.length;
    }
  }
  if (accepted === 0) {
    notify("No marked changes in the selected cells");
    return;
  }
  const applied = await vscode.workspace.applyEdit(edit);
  notify(applied ? `Accepted ${count(accepted)} in the selected cells` : "The changes could not be applied");
}

function activate(context) {
  context.subscriptions.push(
    vscode.commands.registerCommand("acceptMarkedChanges.accept", async (args) => {
      const editor = vscode.window.activeTextEditor;
      const notebookEditor = vscode.window.activeNotebookEditor;
      if (args?.target !== "cells" && editor) return acceptInEditor(editor);
      if (notebookEditor) return acceptInCells(notebookEditor);
      notify("Open a file or a notebook first");
    })
  );
}

module.exports = { activate };
