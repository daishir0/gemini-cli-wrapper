# gemini-cli-wrapper

## Overview
A simple and powerful Python wrapper for Gemini CLI that enables easy automation of various tasks including PDF translation, text translation, Q&A, and code generation. This wrapper handles subprocess execution, error handling, and provides a clean interface for interacting with Gemini AI from Python scripts.

**Key Features:**
- ✅ Universal Gemini CLI wrapper with complete error handling
- ✅ Simple API: just call `gemini_execute(prompt)` and get results
- ✅ Automatic path detection for Gemini CLI
- ✅ **Windows environment support**
- ✅ Example PDF translator included

## Installation

**Note: This tool is designed for Windows environments.**

### Step 1: Clone the repository
```
git clone https://github.com/daishir0/gemini-cli-wrapper
cd gemini-cli-wrapper
```

### Step 2: Install Python dependencies
```
pip install -r requirements.txt
```

### Step 3: Install Gemini CLI
```
npm install -g @google/gemini-cli
```

### Step 4: Authenticate Gemini CLI
```
gemini auth login
```

## Usage

### Basic Usage

```python
from gemini_wrapper import gemini_execute

# Execute a prompt
success, result, error = gemini_execute("What is Python?", timeout=60)

if success:
    print(result)
else:
    print(f"Error: {error}")
```

### PDF Translation Example

Translate a PDF file to Markdown (included as `example_pdf_translator.py`):

```
python example_pdf_translator.py input.pdf output.md
```

### Custom Script Example

Create your own scripts using the wrapper:

```python
from gemini_wrapper import gemini_execute

def translate_text(text):
    """Translate English text to Japanese"""
    prompt = f"Translate the following English to Japanese:\n\n{text}"
    success, result, error = gemini_execute(prompt, timeout=120)
    return result if success else f"(Error: {error})"

# Usage
translated = translate_text("Hello, world!")
print(translated)
```

### Return Value Format

All functions return a tuple: `(success_flag, result, error_message)`

- **On success**: `(True, "response text", "")`
- **On failure**: `(False, "", "error message")`

### Advanced Usage with Class

```python
from gemini_wrapper import GeminiCLI

# Create instance with custom path (optional)
gemini = GeminiCLI(gemini_path="/custom/path/to/gemini")

# Execute prompt
success, result, error = gemini.execute("Your prompt here", timeout=60)
```

## Notes

### Prerequisites
- Python 3.7 or higher
- Node.js (for Gemini CLI installation)
- Gemini CLI installed and authenticated

### Timeout Settings
For long-running tasks, adjust the timeout value:

```python
gemini_execute(prompt, timeout=300)  # 5 minutes
```

### Windows Path Auto-Detection
The wrapper automatically detects Gemini CLI at:
- `%APPDATA%\npm\gemini.cmd`
- Falls back to `gemini` on PATH

### Error Handling
Always check the `success` flag:

```python
success, result, error = gemini_execute(prompt)
if success:
    # Process result
    print(result)
else:
    # Handle error
    print(f"Error: {error}")
```

### API Rate Limits
Gemini CLI free tier limits:
- 60 requests per minute
- 1,000 requests per day

## License
This project is licensed under the MIT License - see the LICENSE file for details.

---

# gemini-cli-wrapper

## 概要
Gemini CLIをPythonから簡単に呼び出すための汎用ラッパーです。PDF翻訳、テキスト翻訳、Q&A、コード生成など、様々なタスクを自動化できます。subprocess実行とエラーハンドリングを完全にカプセル化し、シンプルなインターフェースを提供します。

**主な特徴:**
- ✅ 完全なエラーハンドリングを備えた汎用Gemini CLIラッパー
- ✅ シンプルなAPI: `gemini_execute(prompt)`を呼ぶだけで結果取得
- ✅ Gemini CLIのパス自動検出
- ✅ **Windows環境対応**
- ✅ PDF翻訳のサンプルスクリプト付属

## インストール方法

**注意: このツールはWindows環境専用です。**

### ステップ1: リポジトリをクローン
```
git clone https://github.com/daishir0/gemini-cli-wrapper
cd gemini-cli-wrapper
```

### ステップ2: Python依存パッケージをインストール
```
pip install -r requirements.txt
```

### ステップ3: Gemini CLIをインストール
```
npm install -g @google/gemini-cli
```

### ステップ4: Gemini CLIで認証
```
gemini auth login
```

## 使い方

### 基本的な使い方

```python
from gemini_wrapper import gemini_execute

# プロンプトを実行
success, result, error = gemini_execute("Pythonとは何ですか?", timeout=60)

if success:
    print(result)
else:
    print(f"エラー: {error}")
```

### PDF翻訳の例

PDFファイルをMarkdownに翻訳（`example_pdf_translator.py`として同梱）:

```
python example_pdf_translator.py input.pdf output.md
```

### カスタムスクリプトの例

ラッパーを使って独自のスクリプトを作成:

```python
from gemini_wrapper import gemini_execute

def translate_text(text):
    """英語テキストを日本語に翻訳"""
    prompt = f"以下の英語を日本語に翻訳してください:\n\n{text}"
    success, result, error = gemini_execute(prompt, timeout=120)
    return result if success else f"(エラー: {error})"

# 使用例
translated = translate_text("Hello, world!")
print(translated)
```

### 戻り値の形式

すべての関数は`(成功フラグ, 結果, エラーメッセージ)`のタプルを返します。

- **成功時**: `(True, "レスポンステキスト", "")`
- **失敗時**: `(False, "", "エラーメッセージ")`

### クラスを使った高度な使い方

```python
from gemini_wrapper import GeminiCLI

# カスタムパスを指定してインスタンス作成（オプション）
gemini = GeminiCLI(gemini_path="/custom/path/to/gemini")

# プロンプトを実行
success, result, error = gemini.execute("プロンプト内容", timeout=60)
```

## 注意点

### 前提条件
- Python 3.7以上
- Node.js（Gemini CLIのインストールに必要）
- Gemini CLIのインストールと認証が完了していること

### タイムアウト設定
長時間かかる処理の場合は、タイムアウト値を調整してください:

```python
gemini_execute(prompt, timeout=300)  # 5分
```

### Windowsパスの自動検出
ラッパーは自動的にGemini CLIを以下の場所で検出します:
- `%APPDATA%\npm\gemini.cmd`
- 見つからない場合はPATH上の`gemini`を使用

### エラーハンドリング
必ず`success`フラグをチェックしてください:

```python
success, result, error = gemini_execute(prompt)
if success:
    # 結果を処理
    print(result)
else:
    # エラーを処理
    print(f"エラー: {error}")
```

### APIレート制限
Gemini CLI無料版の制限:
- 1分間に60リクエスト
- 1日に1,000リクエスト

## ライセンス
このプロジェクトはMITライセンスの下でライセンスされています。詳細はLICENSEファイルを参照してください。
