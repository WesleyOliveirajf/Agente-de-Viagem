# Prompt: linhas-guia amarelas nos parênteses (Cursor / VS Code)

Copie o texto abaixo e cole no assistente de IA da outra máquina.

````text
Configure meu editor (Cursor ou VS Code) para mostrar SEMPRE as linhas-guia amarelas ligando os pares de parênteses, colchetes e chaves, mesmo com o cursor fora deles.

Passos:
1. Localize o settings.json de usuário do editor instalado:
   - Cursor: Windows %APPDATA%\Cursor\User\settings.json | macOS ~/Library/Application Support/Cursor/User/settings.json | Linux ~/.config/Cursor/User/settings.json
   - VS Code: mesmos caminhos, trocando "Cursor" por "Code".
2. Faça um backup do arquivo antes de editar.
3. Mescle as chaves abaixo no objeto existente, sem apagar minhas outras configurações e sem duplicar chaves. Se "workbench.colorCustomizations" já existir, adicione as cores dentro dele.

{
  "editor.bracketPairColorization.enabled": true,
  "editor.guides.bracketPairs": true,
  "editor.guides.bracketPairsHorizontal": true,
  "workbench.colorCustomizations": {
    "editorBracketPairGuide.background1": "#f1fa8c",
    "editorBracketPairGuide.background2": "#f1fa8c",
    "editorBracketPairGuide.background3": "#f1fa8c",
    "editorBracketPairGuide.background4": "#f1fa8c",
    "editorBracketPairGuide.background5": "#f1fa8c",
    "editorBracketPairGuide.background6": "#f1fa8c",
    "editorBracketPairGuide.activeBackground1": "#f1fa8c",
    "editorBracketPairGuide.activeBackground2": "#f1fa8c",
    "editorBracketPairGuide.activeBackground3": "#f1fa8c",
    "editorBracketPairGuide.activeBackground4": "#f1fa8c",
    "editorBracketPairGuide.activeBackground5": "#f1fa8c",
    "editorBracketPairGuide.activeBackground6": "#f1fa8c"
  }
}

4. Valide o arquivo depois (vírgulas, chaves duplicadas; lembre que settings.json aceita comentários).
5. Verifique se o .vscode/settings.json do projeto aberto ou o perfil ativo do editor sobrescreve alguma dessas chaves e me avise.
6. No final, diga o que alterou e onde ficou o backup. Se não aplicar na hora, me lembre de rodar "Developer: Reload Window".
````

## Sem IA

`Ctrl+Shift+P` → `Preferences: Open User Settings (JSON)` e mescle o bloco JSON acima no arquivo.

## Desfazer

Apague as cores `editorBracketPairGuide.*` de `workbench.colorCustomizations` e volte `"editor.guides.bracketPairs"` para `"active"`.
