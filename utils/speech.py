"""语音识别模块 - 使用Whisper进行本地语音转文字"""
import tempfile
import os
from typing import Optional


class SpeechRecognizer:
    """语音识别类"""

    def __init__(self, model_name: str = "base"):
        self.model_name = model_name
        self.model = None
        self._load_model()

    def _load_model(self):
        """加载Whisper模型"""
        try:
            import whisper
            self.model = whisper.load_model(self.model_name)
        except ImportError:
            self.model = None
        except Exception:
            self.model = None

    def is_available(self) -> bool:
        """检查语音识别是否可用"""
        return self.model is not None

    def transcribe(self, audio_path: str, language: str = "zh") -> Optional[str]:
        """
        将音频文件转录为文字
        audio_path: 音频文件路径
        language: 语言代码 (zh/en)
        """
        if not self.model:
            return None

        try:
            # 设置语言参数
            options = {}
            if language == "zh":
                options["language"] = "chinese"
            elif language == "en":
                options["language"] = "english"

            result = self.model.transcribe(audio_path, **options)
            return result.get("text", "").strip()

        except Exception as e:
            return None

    @staticmethod
    def save_audio(audio_bytes: bytes, format: str = "webm") -> Optional[str]:
        """保存音频字节到临时文件"""
        try:
            with tempfile.NamedTemporaryFile(
                mode='wb',
                suffix=f'.{format}',
                delete=False
            ) as f:
                f.write(audio_bytes)
                return f.name
        except Exception:
            return None

    @staticmethod
    def cleanup(audio_path: str):
        """删除临时音频文件"""
        try:
            if audio_path and os.path.exists(audio_path):
                os.remove(audio_path)
        except Exception:
            pass
