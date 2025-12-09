"""
Gemini CLI Wrapper Module

Gemini CLIをPythonから簡単に呼び出すための汎用モジュール。
subprocess実行、例外処理、エラーハンドリングを一元化。

このモジュールは完全に汎用的で、特定の用途（翻訳など）に依存しない。
"""

import os
import subprocess
from typing import Optional, Tuple


class GeminiCLI:
    """Gemini CLIの汎用ラッパークラス"""

    def __init__(self, gemini_path: Optional[str] = None):
        """
        Gemini CLIラッパーを初期化

        Args:
            gemini_path: Gemini CLIのパス。Noneの場合は自動検出を試みる
        """
        if gemini_path is None:
            # デフォルトのパスを試す（Windows環境）
            default_path = os.path.join(os.environ.get('APPDATA', ''), 'npm', 'gemini.cmd')
            if os.path.exists(default_path):
                self.gemini_path = default_path
            else:
                # PATH上のgeminiを試す
                self.gemini_path = 'gemini'
        else:
            self.gemini_path = gemini_path

        # 初期化時に動作確認
        self._verify_installation()

    def _verify_installation(self) -> None:
        """Gemini CLIが正しくインストールされているか確認"""
        try:
            subprocess.run(
                [self.gemini_path],
                input='test',
                capture_output=True,
                text=True,
                check=True,
                shell=True,
                timeout=10
            )
        except FileNotFoundError:
            raise RuntimeError(
                f"Gemini CLIが見つかりません: {self.gemini_path}\n"
                "PATHが正しく設定されているか、またはインストールされているか確認してください。"
            )
        except subprocess.TimeoutExpired:
            # タイムアウトは許容（CLIツールの仕様によっては正常）
            pass
        except subprocess.CalledProcessError:
            # エラー終了でもコマンド自体は存在すると見なす
            pass

    def execute(self, prompt: str, timeout: int = 60) -> Tuple[bool, str, str]:
        """
        Gemini CLIにプロンプトを送信して結果を取得

        Args:
            prompt: Geminiに送信するプロンプト
            timeout: タイムアウト時間（秒）

        Returns:
            (成功フラグ, 標準出力, エラーメッセージ)のタプル
            - 成功時: (True, レスポンステキスト, "")
            - 失敗時: (False, "", エラーメッセージ)
        """
        try:
            result = subprocess.run(
                [self.gemini_path],
                input=prompt,
                capture_output=True,
                text=True,
                encoding='utf-8',
                check=True,
                shell=True,
                timeout=timeout
            )
            return True, result.stdout, ""

        except subprocess.TimeoutExpired:
            error_msg = f"タイムアウト: {timeout}秒以内に応答がありませんでした"
            return False, "", error_msg

        except subprocess.CalledProcessError as e:
            error_msg = f"Gemini CLI実行エラー:\n{e.stderr.strip()}"
            return False, "", error_msg

        except Exception as e:
            error_msg = f"予期せぬエラー: {e}"
            return False, "", error_msg


# シングルトンインスタンス（使い回し用）
_default_instance: Optional[GeminiCLI] = None


def get_gemini_cli(gemini_path: Optional[str] = None) -> GeminiCLI:
    """
    GeminiCLIインスタンスを取得（シングルトンパターン）

    Args:
        gemini_path: Gemini CLIのパス。Noneの場合はデフォルトインスタンスを返す

    Returns:
        GeminiCLIインスタンス
    """
    global _default_instance

    if gemini_path is None:
        if _default_instance is None:
            _default_instance = GeminiCLI()
        return _default_instance
    else:
        return GeminiCLI(gemini_path)


def gemini_execute(prompt: str, timeout: int = 60) -> Tuple[bool, str, str]:
    """
    Gemini CLIにプロンプトを送信（簡易インターフェース）

    Args:
        prompt: プロンプト
        timeout: タイムアウト時間（秒）

    Returns:
        (成功フラグ, 出力, エラーメッセージ)
    """
    cli = get_gemini_cli()
    return cli.execute(prompt, timeout)
