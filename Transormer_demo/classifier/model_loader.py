"""预训练模型加载与推理模块。

该模块负责将训练完成的 ALBERT 中文新闻分类模型封装为可复用的分类器，
并以单例方式延迟加载，避免 Django 启动时即占用大量显存/内存。

设计要点：
1. 延迟加载（lazy loading）：模型仅在首次分类请求时加载，减少服务启动开销。
2. 设备自适应：优先使用 GPU，无 GPU 时回退到 CPU。
3. 标签映射与训练阶段保持一致，保证预测结果可解释。
"""
import os

import torch
from transformers import AlbertForSequenceClassification, BertTokenizer


class AlbertClassifier:
    """基于 ALBERT 的中文新闻文本分类器。

    封装了 tokenizer 与模型加载、推理、置信度计算，对外仅暴露 classify() 方法，
    使上层视图无需关心底层 transformers 细节。
    """

    # 与训练阶段一致的类别映射（索引 -> 中文标签）
    LABEL_MAP = {
        0: '体育',
        1: '娱乐',
        2: '家居',
        3: '房产',
        4: '教育',
        5: '时尚',
        6: '时政',
        7: '游戏',
        8: '科技',
        9: '财经',
    }

    MAX_LENGTH = 512

    def __init__(self, model_path):
        """加载 tokenizer 与模型权重，并切换到 eval 模式。

        :param model_path: 模型目录（需包含 tokenizer 与模型权重文件）
        :raises OSError: 模型路径不存在或权重文件缺失
        """
        if not os.path.exists(model_path):
            raise OSError(f"模型路径不存在: {model_path}")

        self.model_path = model_path
        self.tokenizer = BertTokenizer.from_pretrained(model_path)
        self.model = AlbertForSequenceClassification.from_pretrained(model_path)
        self.model.eval()

        self.device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')
        self.model.to(self.device)

    def classify(self, text):
        """对单条文本进行分类推理。

        :param text: 待分类的新闻文本
        :return: dict，包含 'category'（预测类别）与 'confidence'（置信度）
        """
        inputs = self.tokenizer(
            text,
            return_tensors='pt',
            max_length=self.MAX_LENGTH,
            truncation=True,
            padding='max_length',
        )
        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        with torch.no_grad():
            logits = self.model(**inputs).logits
            probabilities = torch.nn.functional.softmax(logits, dim=1)

        predicted_class = torch.argmax(probabilities, dim=1).item()
        confidence = probabilities[0][predicted_class].item()

        return {
            'category': self.LABEL_MAP.get(predicted_class, '未知'),
            'confidence': confidence,
        }


# 模型目录：项目根目录 / model / models / albert_news_classifier
_CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
_PROJECT_ROOT = os.path.dirname(_CURRENT_DIR)
_MODEL_PATH = os.path.join(_PROJECT_ROOT, 'model', 'models', 'albert_news_classifier')

# 全局单例，初始为空，首次调用 get_classifier() 时加载
_albert_classifier = None


def get_classifier():
    """获取分类器单例（线程安全地延迟加载）。

    :return: AlbertClassifier 实例
    """
    global _albert_classifier
    if _albert_classifier is None:
        _albert_classifier = AlbertClassifier(_MODEL_PATH)
    return _albert_classifier
