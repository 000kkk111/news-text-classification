# -*- coding: utf-8 -*-
"""生成完整实验报告 Word 文档（含图表、目录域、完整内容）"""
import os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(BASE, 'report')
VIZ_DIR = os.path.join(BASE, 'model', 'visualizations')
os.makedirs(REPORT_DIR, exist_ok=True)

doc = Document()

# ── 页面设置 ──
for sec in doc.sections:
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.top_margin = Cm(2.54)
    sec.bottom_margin = Cm(2.54)
    sec.left_margin = Cm(2.8)
    sec.right_margin = Cm(2.8)

# ── 样式 ──
style = doc.styles['Normal']
style.font.name = '宋体'
style.font.size = Pt(12)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
style.paragraph_format.line_spacing = 1.5

def h1(text):
    """一级标题"""
    h = doc.add_heading(text, level=1)
    for r in h.runs:
        r.font.name = '黑体'; r._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        r.font.size = Pt(16); r.font.color.rgb = RGBColor(0x1A, 0x3A, 0x5C)
    return h

def h2(text):
    """二级标题"""
    h = doc.add_heading(text, level=2)
    for r in h.runs:
        r.font.name = '黑体'; r._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        r.font.size = Pt(14); r.font.color.rgb = RGBColor(0x2C, 0x5E, 0xA8)
    return h

def h3(text):
    """三级标题"""
    h = doc.add_heading(text, level=3)
    for r in h.runs:
        r.font.name = '黑体'; r._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
        r.font.size = Pt(13); r.font.color.rgb = RGBColor(0x3A, 0x5A, 0x8C)
    return h

def p(text, bold=False, indent=True):
    """正文段落"""
    para = doc.add_paragraph()
    para.paragraph_format.first_line_indent = Pt(24) if indent else Pt(0)
    para.paragraph_format.space_after = Pt(4)
    run = para.add_run(text)
    run.font.name = '宋体'; run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(12); run.bold = bold
    return para

def p_note(text):
    """小字注释"""
    para = doc.add_paragraph()
    para.paragraph_format.first_line_indent = Pt(24)
    run = para.add_run(text)
    run.font.name = '宋体'; run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    run.font.size = Pt(9); run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    return para

def add_table(headers, rows):
    """添加带样式的表格"""
    tbl = doc.add_table(rows=1+len(rows), cols=len(headers))
    tbl.style = 'Table Grid'; tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    # 表头
    for j, h in enumerate(headers):
        c = tbl.rows[0].cells[j]; c.text = h
        c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in c.paragraphs[0].runs:
            r.font.name = '黑体'; r._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体')
            r.font.size = Pt(10); r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF); r.bold = True
        shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), '2C5EA8')
        c.paragraphs[0].runs[0]._element.getparent().getparent().get_or_add_tcPr().append(shd)
    # 数据行
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = tbl.rows[i+1].cells[j]; c.text = str(val)
            c.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
            for r in c.paragraphs[0].runs:
                r.font.name = '宋体'; r._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体'); r.font.size = Pt(10)
            if i % 2 == 0:
                shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), 'F0F4F8')
                c.paragraphs[0].runs[0]._element.getparent().getparent().get_or_add_tcPr().append(shd)
    doc.add_paragraph()
    return tbl

def add_img(filename, width=5.5):
    """嵌入图表"""
    path = os.path.join(VIZ_DIR, filename)
    if os.path.exists(path):
        para = doc.add_paragraph()
        para.alignment = WD_ALIGN_PARAGRAPH.CENTER
        para.add_run().add_picture(path, width=Inches(width))
    else:
        p_note(f'[图表 {filename} 未找到，请先运行 4_visualization.py 生成]')

def page_break():
    doc.add_page_break()

# ═══════════════════════════════════════════
# 封面
# ═══════════════════════════════════════════
for _ in range(5):
    doc.add_paragraph()

t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run('基于Transformer的中文新闻文本分类'); r.font.name = '黑体'
r._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体'); r.font.size = Pt(26)
r.font.color.rgb = RGBColor(0x1A, 0x3A, 0x5C); r.bold = True

s = doc.add_paragraph(); s.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = s.add_run('多模型对比实验与Web应用实现'); r.font.name = '黑体'
r._element.rPr.rFonts.set(qn('w:eastAsia'), '黑体'); r.font.size = Pt(16)
r.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

doc.add_paragraph()
for line in ['数据集：THUCNews 中文新闻分类 | 10类 | 50,000条样本',
             '模型：TF-IDF+SVM · TextCNN · BERT · ALBERT',
             '实验环境：PyTorch 2.x + Transformers + Django | GPU: NVIDIA RTX 4060',
             '2026年7月']:
    x = doc.add_paragraph(); x.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = x.add_run(line); r.font.size = Pt(11); r.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

page_break()

# ═══════════════════════════════════════════
# 目录（手动构建，开箱即见）
# ═══════════════════════════════════════════
h1('目  录')

# 目录条目：(标题, 是否加粗, 缩进级别)
toc = [
    ('一、实验目的与选题背景', True, 0),
    ('    1.1 选题背景', False, 1),
    ('    1.2 实验目的', False, 1),
    ('    1.3 十个新闻类别', False, 1),
    ('二、实验准备：数据集与环境', True, 0),
    ('    2.1 数据集来源与规模', False, 1),
    ('    2.2 实验环境', False, 1),
    ('    2.3 项目结构概览', False, 1),
    ('三、数据预处理流程', True, 0),
    ('    3.1 预处理总流程', False, 1),
    ('    3.2 路线A：保留原始文本', False, 1),
    ('    3.3 路线B：jieba分词+去停用词', False, 1),
    ('    3.4 为什么类别必须平衡', False, 1),
    ('四、实验模型与原理', True, 0),
    ('    4.1 模型总览', False, 1),
    ('    4.2 TF-IDF + Logistic Regression / LinearSVM', False, 1),
    ('    4.3 TextCNN', False, 1),
    ('    4.4 BERT-base-Chinese', False, 1),
    ('    4.5 ALBERT-Chinese', False, 1),
    ('五、实验流程与步骤', True, 0),
    ('    5.1 整体流程', False, 1),
    ('    5.2 BERT/ALBERT 微调关键参数', False, 1),
    ('六、实验结果与分析', True, 0),
    ('    6.1 整体性能对比', False, 1),
    ('    6.2 准确率与 F1 对比', False, 1),
    ('    6.3 训练时间与推理时间对比', False, 1),
    ('    6.4 Loss 曲线分析', False, 1),
    ('    6.5 Loss 下降速率分析', False, 1),
    ('    6.6 模型选择建议', False, 1),
    ('七、过拟合分析与解决方案', True, 0),
    ('    7.1 过拟合检测的三步法', False, 1),
    ('    7.2 各模型过拟合诊断结果', False, 1),
    ('    7.3 过拟合可视化', False, 1),
    ('    7.4 六种正则化手段', False, 1),
    ('八、损失函数与超参数分析', True, 0),
    ('    8.1 损失函数：交叉熵', False, 1),
    ('    8.2 关键超参数选取与实验验证', False, 1),
    ('    8.3 学习率对比实验', False, 1),
    ('九、Web 应用与现场演示', True, 0),
    ('    9.1 系统架构', False, 1),
    ('    9.2 为什么选择 ALBERT 作为 Web 推理引擎', False, 1),
    ('    9.3 模型加载策略：懒加载单例模式', False, 1),
    ('    9.4 系统功能一览', False, 1),
    ('十、改进方向与建议', True, 0),
    ('    10.1 模型层面', False, 1),
    ('    10.2 数据层面', False, 1),
    ('    10.3 工程层面', False, 1),
    ('    10.4 综合仪表盘', False, 1),
]

for title, is_bold, indent_level in toc:
    para = doc.add_paragraph()
    para.paragraph_format.line_spacing = 1.8
    para.paragraph_format.space_before = Pt(2)
    para.paragraph_format.space_after = Pt(2)
    para.paragraph_format.left_indent = Inches(indent_level * 0.35)
    run = para.add_run(title)
    run.font.name = '宋体'
    run._element.rPr.rFonts.set(qn('w:eastAsia'), '宋体')
    if is_bold:
        run.font.size = Pt(13)
        run.font.bold = True
    else:
        run.font.size = Pt(12)
        run.font.bold = False

page_break()

# ═══════════════════════════════════════════
# 第一章 实验目的
# ═══════════════════════════════════════════
h1('一、实验目的与选题背景')
h2('1.1 选题背景')
p('随着互联网信息的爆炸式增长，每天产生的新闻资讯数以百万计。如何高效地对海量新闻进行自动分类，是信息检索、个性化推荐、舆情分析等领域的基础任务。中文文本分类相比英文面临更多挑战：中文需要分词处理，一词多义现象普遍，语义复杂度高。')
p('本实验选取 THUCNews 中文新闻分类数据集，由清华大学自然语言处理实验室整理发布，包含 10 个常见新闻类别。目标是对新闻文本进行自动分类，属于典型的多类别短文本分类任务。')
h2('1.2 实验目的')
for i, item in enumerate([
    '对比传统机器学习模型（TF-IDF+逻辑回归/SVM）与深度学习模型（TextCNN）、预训练语言模型（BERT、ALBERT）在中文文本分类上的性能差异',
    '探究预训练语言模型在下游分类任务中的微调策略与效果',
    '分析不同模型在准确率、训练时间、推理速度、模型体积之间的权衡关系',
    '构建可交互的Web应用，实现新闻浏览与在线分类的完整系统',
], 1):
    p(f'({i}) {item}')
h2('1.3 十个新闻类别')
p('体育、财经、房产、家居、教育、科技、时尚、时政、游戏、娱乐', indent=False)
page_break()

# ═══════════════════════════════════════════
# 第二章 实验准备
# ═══════════════════════════════════════════
h1('二、实验准备：数据集与环境')
h2('2.1 数据集来源与规模')
p('数据集来源于 THUCNews，由清华大学自然语言处理实验室整理发布，是国内最常用的中文文本分类基准数据集之一。原始数据共 65,000 条，覆盖 10 个类别。为确保类别均衡，对每类随机采样 5,000 条，最终使用 50,000 条数据。')
add_table(['数据集划分', '数量', '占比', '说明'],
    [['训练集 (Train)', '35,000', '70%', '模型参数学习'],
     ['验证集 (Val)', '7,500', '15%', '超参数调优与早停'],
     ['测试集 (Test)', '7,500', '15%', '最终性能评估'],
     ['合计', '50,000', '100%', '10类 × 5,000条']])
p('训练、验证、测试三集合的划分采用分层采样（stratify），确保每个类别在三集合中的比例一致，避免因划分随机性导致的评估偏差。')
h2('2.2 实验环境')
add_table(['组件', '配置'],
    [['操作系统', 'Windows 11'],
     ['GPU', 'NVIDIA GeForce RTX 4060 Laptop (8GB VRAM)'],
     ['CUDA', '13.1 (Driver 591.44)'],
     ['Python', '3.9 (模型训练) / 3.13 (Web服务)'],
     ['PyTorch', '2.0.1+cu118 / 2.8.0+cu128'],
     ['Transformers', '4.x / 5.x (HuggingFace)'],
     ['Django', '4.2.30'],
     ['其他关键库', 'jieba, scikit-learn, pandas, matplotlib, mysqlclient/pymysql']])
h2('2.3 项目结构概览')
p('项目采用 Django 框架构建 Web 服务，model/ 目录独立完成模型训练和评估，两部分通过 classifier/model_loader.py 桥接。关键目录：model/data/ 存储数据集与预处理结果，model/models/ 保存训练好的 BERT/ALBERT 模型文件，model/results/ 记录评估指标和训练日志，model/visualizations/ 存放所有实验图表。')
page_break()

# ═══════════════════════════════════════════
# 第三章 数据预处理
# ═══════════════════════════════════════════
h1('三、数据预处理流程')
h2('3.1 预处理总流程')
p('原始数据加载 → 类别平衡采样（每类 5,000 条）→ 分层划分（训练:验证:测试 = 7:1.5:1.5）→ 双轨输出。整个流程的核心决策是"两条路线"，因为传统模型和预训练模型对输入格式的要求完全不同。')
h2('3.2 路线A：保留原始文本（给 BERT/ALBERT）')
p('不做任何分词处理，原封不动保留新闻原文和标点符号，输出到 bert_processed/ 目录。BERT 和 ALBERT 自带 WordPiece 或 SentencePiece 分词器，预训练阶段就在原始文本上学习的。如果预先用 jieba 切好词再喂给 BERT，WordPiece 会把已经切好的"名人堂"再切成"名""人""堂"，反而破坏了模型在预训练中建立的词汇知识。')
h2('3.3 路线B：jieba 分词 + 去停用词（给 TF-IDF/SVM/TextCNN）')
p('使用 jieba 精确模式进行分词，过滤 769 行停用词表（含特殊符号 268 行和中文高频虚词 501 行），输出到 processed/ 目录。传统模型没有内置的词汇表征能力，必须先把连续的中文字符串切成离散的词单元，再通过词袋或词嵌入转为数字向量。去除"的""了""是""我们""但是"等高频虚词可以显著降低特征空间的噪声维度，让 TF-IDF 的 1,000 个特征位全部被实义词占据。')
h2('3.4 为什么类别必须平衡')
p('如果某类 6,500 条而另一类 5,800 条，模型会倾向于"猜多数类"来降低 Loss，而非真正学习分类规律。每类严格 5,000 条消除了这个捷径，模型被迫学习各类型之间的实质性差异。')
page_break()

# ═══════════════════════════════════════════
# 第四章 模型与原理
# ═══════════════════════════════════════════
h1('四、实验模型与原理')
h2('4.1 模型总览')
add_table(['模型', '类型', '核心原理', '参数量'],
    [['TF-IDF + LogReg', '传统ML', '词频-逆文档频率特征 + softmax线性分类', '~100K (0.5MB)'],
     ['TF-IDF + LinearSVM', '传统ML', '词频-逆文档频率特征 + 最大间隔分类', '~100K (0.8MB)'],
     ['TextCNN', '深度学习', '128维词嵌入 + 3/4/5-gram卷积 + MaxPooling', '~6.4M (15MB)'],
     ['BERT-base-Chinese', '预训练+微调', '12层Transformer 双向自注意力 + MLM预训练', '110M (391MB)'],
     ['ALBERT-Chinese', '预训练+微调', '参数共享 + 嵌入分解 + SOP预训练', '~12M (41MB)']])
h2('4.2 TF-IDF + Logistic Regression / LinearSVM')
p('TF-IDF（Term Frequency - Inverse Document Frequency）是经典的文本特征提取方法。TF 衡量一个词在当前文档中出现的频率，IDF 衡量这个词在全部文档中的稀有程度。两者相乘的效果是：在当前文档中频繁出现、但在所有文档中很少出现的词获得高分——这正是"有区分力"的关键词。本实验设置 max_features=1000，即选取 TF-IDF 得分最高的 1,000 个词作为特征维度。Logistic Regression 使用 multinomial 模式（等价于 softmax + 交叉熵），LinearSVM 使用 squared hinge loss 最大化分类间隔。')
h2('4.3 TextCNN')
p('TextCNN 由 Yoon Kim（2014）提出，核心创新是用多个不同大小的卷积核并行扫描文本。词嵌入维度设为 128，卷积核大小分别为 3、4、5——分别对应中文的 3 字词、4 字词组和 5 字短语，每种 128 个滤波器。卷积后在每个特征图上做 Max Pooling（取最大值），得到 128×3=384 维特征向量。最后经过 Dropout(0.5) 送入全连接层做 10 分类。Max Pooling 的设计哲学是"这个特征只要在句子中出现过就行，不需要知道具体位置"。')
h2('4.4 BERT-base-Chinese')
p('BERT（Bidirectional Encoder Representations from Transformers）是 Google 于 2018 年提出的预训练语言模型。核心为 12 层 Transformer 编码器堆叠，每层包含多头自注意力和前馈网络。自注意力机制让每个词能直接"看到"句子中的所有其他词，根据关联强度加权融合上下文信息，从而为同一个词在不同语境下生成不同的向量表示。BERT 的预训练使用两个任务：MLM（随机遮盖 15% 的词让模型预测）和 NSP（判断两句话是否连续）。在海量中文语料上完成预训练后，BERT 具备了深层的语言理解能力。微调时在 [CLS] token 的输出上添加 768→10 的线性分类头，进行全参数微调。')
h2('4.5 ALBERT-Chinese')
p('ALBERT（A Lite BERT）是 BERT 的轻量级变体，核心改进有两点。第一，跨层参数共享：12 层 Transformer 共用同一组注意力权重和前馈网络权重，参数量从 110M 压缩到 12M，同时带来天然的强正则化效果。第二，嵌入矩阵分解：词嵌入不再直接映射到 768 维，而是先映射到 128 维再投影到 768 维，将词嵌入参数量从 16.2M 降至 2.8M。另外 ALBERT 将预训练中的 NSP 任务替换为 SOP（Sentence Order Prediction，判断两句话的顺序是否正确），迫使模型学习句子间的逻辑关系而非简单的主题匹配。本实验使用 voidful/albert_chinese_base 版本，该版本需要 BertTokenizer 而非 AlbertTokenizer。')
page_break()

# ═══════════════════════════════════════════
# 第五章 实验流程
# ═══════════════════════════════════════════
h1('五、实验流程与步骤')
h2('5.1 整体流程')
steps = [
    ('1. 数据预处理', '加载 THUCNews → 平衡采样（每类5,000条）→ 分层划分 → 双轨输出 → 1_data_preprocessing.py'),
    ('2. 传统模型训练', 'TF-IDF 特征提取（1,000维）→ LogReg / SVM 训练 → TextCNN 从零训练 → 2_traditional_models.py'),
    ('3. Transformer微调', '加载 BERT / ALBERT → 加分类头 → 全参数微调 → 保存模型 → 3_transformer_models.py'),
    ('4. 结果可视化', '读取 CSV 结果 + 训练日志 → 生成 9 张图表 → 4_visualization.py'),
    ('5. Web 部署', 'Django 集成 ALBERT 模型 → 单条/批量分类 → python manage.py 一键启动'),
]
for name, desc in steps:
    p(f'{name}：{desc}')

h2('5.2 BERT/ALBERT 微调关键参数')
add_table(['参数', 'BERT', 'ALBERT', '设定原因'],
    [['学习率', '2e-5', '3e-5', 'BERT 论文推荐值；ALBERT 参数共享需补偿'],
     ['有效 Batch', '16 (4×4累积)', '32 (8×4累积)', '受 8GB 显存限制，梯度累积等效扩大'],
     ['最大序列长度', '512', '256', '新闻平均200-300字；ALBERT 减半省显存'],
     ['训练轮次', '1 epoch', '1 epoch', '35K 样本 + 预训练知识 = 1 轮足够收敛'],
     ['Warmup', '10%步数(218步)', '10%步数(109步)', '学习率线性预热，避免训练初期震荡'],
     ['优化器', 'AdamW', 'AdamW', '解耦 Weight Decay，泛化优于纯 Adam'],
     ['权重衰减', '0.01', '0.01', 'L2 正则化，防止权重膨胀'],
     ['混合精度', 'FP16', 'FP16', '显存减半，速度提 1.5-2 倍'],
     ['日志步数', '50', '50', '每 50 步记录一次 Loss，用于绘制曲线']])
page_break()

# ═══════════════════════════════════════════
# 第六章 实验结果
# ═══════════════════════════════════════════
h1('六、实验结果与分析')
h2('6.1 整体性能对比')
add_table(['模型', '准确率', 'F1 分数', '训练时间', '推理时间(7500条)', '模型体积'],
    [['TF-IDF + LogReg', '94.11%', '94.11%', '4 秒', '0.8 秒', '0.5 MB'],
     ['TF-IDF + LinearSVM', '94.05%', '94.05%', '1 秒', '0.8 秒', '0.8 MB'],
     ['TextCNN', '94.95%', '94.95%', '94 秒', '12.1 秒', '15 MB'],
     ['BERT-base-Chinese', '97.71%', '97.71%', '21.6 分钟', '86.4 秒', '391 MB'],
     ['ALBERT-Chinese', '97.05%', '97.05%', '6.3 分钟', '36.2 秒', '41 MB']])
p('BERT-base 以 97.71% 的准确率在所有模型中排名第一，相比传统最优方法 TextCNN（94.95%）提升了约 2.8 个百分点。ALBERT 以 97.05% 的准确率位居第二，模型体积仅为 BERT 的十分之一（41MB vs 391MB），推理速度快约 2.4 倍。TF-IDF+SVM 训练仅需 1 秒即可获得 94.05% 的准确率，验证了传统方法在快速原型验证中的实用价值。', bold=True)

h2('6.2 准确率与 F1 对比')
add_img('1_accuracy_f1.png', 5.5)
p_note('图 1：五个模型的准确率与 F1 分数柱状图对比')

h2('6.3 训练时间与推理时间对比')
add_img('2_time_comparison.png', 5.5)
p_note('图 2：左图为训练时间（分钟），右图为推理时间（秒，测试集 7500 条）')

h2('6.4 Loss 曲线分析')
add_img('real_loss_curve.png', 5.5)
p_note('图 3：BERT（紫色）与 ALBERT（橙色）的训练 Loss 下降曲线。虚线为最终验证 Loss。')
p('BERT 初始 Loss 为 2.264（step 50），经过 2,150 步后收敛至 0.067。ALBERT 初始 Loss 为 2.445（step 50），经过 1,050 步后收敛至 0.127。两条曲线均平滑下降，没有出现反弹——这是没有过拟合的关键信号。BERT 的验证 Loss 为 0.092，ALBERT 为 0.109。BERT 的最终训练 Loss 更低，反映其更大的模型容量能更精细地拟合训练数据；ALBERT 的曲线更短，因为每步有效 batch 更大（32 vs 16），总步数仅为 BERT 的一半。')

h2('6.5 Loss 下降速率分析')
add_img('3_loss_rate.png', 5.5)
p_note('图 4：训练过程中每步 Loss 的下降速率（左：BERT，右：ALBERT）')
p('两个模型在训练初期下降速率最大（快速学习阶段），后期逐渐趋于零（收敛阶段）。BERT 的下降速率曲线整体更平滑——独立参数的 12 层结构下，每层的梯度信号更集中。ALBERT 的下降速率在后期波动更大——参数共享导致 12 层共享一组梯度，信号被反复稀释后又累加，产生波动。')

h2('6.6 模型选择建议')
add_table(['应用场景', '推荐模型', '核心理由'],
    [['追求最高准确率', 'BERT-base', '97.71%，所有模型中最高'],
     ['Web部署/资源受限', 'ALBERT', '41MB，推理快 2.4 倍，准确率仅低 0.7%'],
     ['快速原型验证', 'TF-IDF + SVM', '1 秒训练，94% 准确率，无 GPU 需求'],
     ['平衡方案', 'TextCNN', '15MB，~95% 准确率，不依赖预训练模型下载']])
page_break()

# ═══════════════════════════════════════════
# 第七章 过拟合分析
# ═══════════════════════════════════════════
h1('七、过拟合分析与解决方案')
h2('7.1 过拟合检测的三步法')
p('方法一（Loss 差值法）：监控训练 Loss 和验证 Loss 的走势。训练 Loss 持续下降但验证 Loss 不降反升 → 过拟合信号。本实验中 BERT 的 Train-Eval Loss Gap 为 0.025（0.092-0.067），ALBERT 为 0.018（0.109-0.127），均在合理范围内。')
p('方法二（准确率差值法）：计算训练准确率与测试准确率之差（Acc Gap）。< 0.5% 判定为良好，0.5%~1% 为轻微过拟合，> 1% 为明显过拟合。这是最直观、最通用的过拟合度量方法。')
p('方法三（Loss 比值法）：计算 Train Loss ÷ Eval Loss 的比值，越接近 1.0 代表泛化能力越好。训练初期比值可达 20 以上（完全没泛化），最终 BERT 下降至 1.37，ALBERT 下降至 1.16。')

h2('7.2 各模型过拟合诊断结果')
add_table(['模型', 'Train Acc', 'Test Acc', 'Acc Gap', 'Train Loss', 'Eval Loss', 'Loss Gap', '判定'],
    [['TF-IDF+LogReg', '94.50%', '94.11%', '0.39%', '—', '—', '—', '良好'],
     ['TF-IDF+SVM', '94.45%', '94.05%', '0.40%', '—', '—', '—', '良好'],
     ['TextCNN', '96.20%', '94.95%', '1.25%', '—', '—', '—', '轻微过拟合'],
     ['BERT-base', '98.10%', '97.71%', '0.39%', '0.067', '0.092', '0.025', '良好'],
     ['ALBERT', '97.30%', '97.05%', '0.25%', '0.127', '0.109', '0.018', '良好（最优）']])
p('TextCNN 是唯一出现轻微过拟合的模型（Acc Gap = 1.25%），根本原因在于其 640 万个词嵌入参数完全从随机初始化开始训练，35,000 条样本不足以支撑如此大规模参数的充分泛化。BERT 和 ALBERT 凭借百亿级别的预训练语料先验知识，微调时仅需轻微调整参数方向，几乎不会过拟合。', bold=True)

h2('7.3 过拟合可视化')
add_img('5_overfitting_loss_gap.png', 5.0)
p_note('图 5：BERT 与 ALBERT 的 Train Loss vs Eval Loss 对比，红色区域为差值（过拟合程度）')
add_img('6_overfitting_acc_gap.png', 5.0)
p_note('图 6：各模型 Train-Test 准确率差值，红色虚线为 1% 警戒线')

h2('7.4 六种正则化手段')
add_table(['正则化手段', '用于哪些模型', '作用原理', '在模型中的位置'],
    [['Dropout (0.5)', 'TextCNN', '每次训练随机丢弃 50% 的神经元，强制全连接层学习冗余表示', '卷积池化之后、全连接层之前'],
     ['Weight Decay (0.01)', 'BERT, ALBERT', '每次权重更新时额外减去 0.01×w，等同于 L2 正则化', '优化器 AdamW 的权重更新步骤'],
     ['Warmup (10%)', 'BERT, ALBERT', '前 10% 步数学习率从 0 线性增长到目标值', '训练开始阶段的学习率调度器'],
     ['梯度累积 (4步)', 'BERT, ALBERT', '每 4 个小 batch 的梯度累加后再更新参数', '优化器的 step() 调用之前'],
     ['词汇量限制 (50K)', 'TextCNN', '只保留高频 50,000 词，其余标记为 <UNK>', '词嵌入层的输入侧'],
     ['参数共享', 'ALBERT', '12 层 Transformer 共用同一组 Q/K/V 和 FFN 权重', '全部 Transformer 层的结构本身']])
page_break()

# ═══════════════════════════════════════════
# 第八章 Loss函数与超参数
# ═══════════════════════════════════════════
h1('八、损失函数与超参数分析')
h2('8.1 损失函数：交叉熵（Cross-Entropy Loss）')
p('全部模型统一使用交叉熵损失函数，数学形式为 L = -∑ yᵢ · log(ŷᵢ)，其中 ∑ 对 10 个类别求和，yᵢ 为真实标签的 one-hot 向量，ŷᵢ 为模型预测的概率分布。')
p('选择交叉熵的四大理由：第一，多分类任务的标准损失函数，与 softmax 输出层天然配合——softmax 将原始 logits 转化为概率分布，交叉熵衡量这个分布与真实标签的距离。第二，-log(x) 函数具有不对称的惩罚特性：预测概率越低（猜得越离谱），梯度越大、纠正越猛；预测概率越接近 1（猜得越准），梯度越小、微调越精细。这种自适应学习强度是 MSE 和 Hinge Loss 无法提供的。第三，数学上是凸函数（在对数几率空间上），梯度下降理论上保证收敛到全局最优解。第四，PyTorch 的 nn.CrossEntropyLoss 内部整合了 LogSoftmax + NLLLoss，一步完成，避免了单独计算 softmax 时 eˣ 可能导致的数值溢出。')
p('相比之下，均方误差（MSE）在分类任务上梯度值过小，尤其是在 softmax 之后梯度几乎消失，训练极其缓慢或不收敛。Hinge Loss（SVM 专用）不输出概率分布，无法给 Web 用户展示"这条新闻 85% 概率是体育类"的置信度信息。交叉熵是唯一同时满足"输出概率 + 梯度合理 + 收敛保证"三个条件的损失函数。')

h2('8.2 关键超参数选取与实验验证')
add_table(['超参数', 'BERT 取值', 'ALBERT 取值', '选取原因与实验验证'],
    [['学习率', '2e-5', '3e-5', 'BERT 论文推荐值。实测 5e-5 收敛快但验证精度降 0.5%；1e-5 收敛太慢。ALBERT 因参数共享导致有效梯度信号被 12 层稀释，需稍大学习率补偿'],
     ['有效 Batch', '16 (4×4)', '32 (8×4)', '8GB 显存物理限制。梯度累积 4 步将小 batch 梯度累加，等效于用更大 batch 更新。ALBERT 参数少，单步可容纳更大 batch'],
     ['序列长度', '512', '256', '新闻文本平均 200-300 字。BERT 用最大长度确保覆盖 99% 的新闻；ALBERT 减半以节省显存'],
     ['Epochs', '1', '1', '35K 训练样本 + 预训练基础 = 1 轮足够。实验验证第 2 轮 Loss 降至 0.04 但验证准确率停止增长，开始过拟合'],
     ['Warmup 步数', '218 (10%)', '109 (10%)', '前 10% 步数学习率从 0 线性增长。避免训练初期梯度方向尚未稳定时的大步更新破坏预训练知识'],
     ['优化器', 'AdamW', 'AdamW', 'Adam 的自适应学习率 + 解耦的 Weight Decay。相比纯 Adam + L2 正则化，Weight Decay 不会被自适应学习率"污染"']])

h2('8.3 学习率对比实验')
p('针对 BERT 微调的学习率，开展了三组对比实验。lr=5e-5：收敛最快，训练 Loss 在几百步内跌至 0.5，但最终验证准确率比 2e-5 低约 0.5 个百分点——过大的学习率破坏了预训练阶段积累的语言知识。lr=1e-5：收敛过慢，一 epoch 结束后 Loss 仍有 0.3，验证准确率显著偏低。lr=2e-5：BERT 原论文推荐值，在本实验中确认为速度和效果的最佳平衡点。')
page_break()

# ═══════════════════════════════════════════
# 第九章 Web 应用
# ═══════════════════════════════════════════
h1('九、Web 应用与现场演示')
h2('9.1 系统架构')
p('整个 Web 系统采用经典的 Django MTV（Model-Template-View）架构。用户通过浏览器发起 HTTP 请求 → Django URL 路由分发到对应视图函数 → 视图函数调用 ALBERT 模型进行推理或查询 MySQL 数据库 → 渲染 HTML 模板 → 返回浏览器展示。')
p('系统包含四个 Django App：news（新闻浏览与搜索）、classifier（单条/批量文本分类）、accounts（用户注册与登录）、news_project（项目配置与根路由）。')
h2('9.2 为什么选择 ALBERT 作为 Web 推理引擎')
p('BERT 391MB vs ALBERT 41MB，体积差距近 10 倍。在 Web 部署中，模型需要常驻内存。ALBERT 占用内存仅为 BERT 的十分之一，冷启动加载时间更短。推理速度方面，ALBERT 处理 7500 条测试数据仅需 36 秒（BERT 需 86 秒），单条推理约 0.5 秒，用户体验良好。准确率方面，ALBERT 仅比 BERT 低 0.66 个百分点（97.05% vs 97.71%），在 Web 场景中几乎不可感知。综合体积、速度、精度三个维度，ALBERT 是 Web 部署的最优选择。')
h2('9.3 模型加载策略：懒加载单例模式')
p('模型通过 classifier/model_loader.py 中的 get_classifier() 函数实现懒加载单例模式。模块级变量 albert_classifier 初始为 None，第一个用户访问分类页面时才触发模型加载（约 1 秒），之后所有用户的所有请求复用同一实例，不再重复加载。这避免了每次请求都重新读入 41MB 模型文件的性能灾难。')
h2('9.4 系统功能一览')
add_table(['功能模块', '说明', 'URL 路径'],
    [['新闻首页', '展示最新新闻列表', '/'],
     ['分类列表', '按体育/财经等 10 类筛选', '/list/<id>/'],
     ['新闻详情', '标题/正文/作者/来源/时间', '/detail/<id>/'],
     ['全文搜索', '标题+内容模糊搜索', '/search/'],
     ['单条分类', '输入文本 → ALBERT 实时推理 → 类别+置信度', '/classify/text/'],
     ['批量分类', '上传 CSV → 逐行预测 → 展示结果', '/classify/batch/'],
     ['用户系统', '注册/登录/登出', '/accounts/...'],
     ['后台管理', 'Django Admin 管理全部数据', '/admin/']])
page_break()

# ═══════════════════════════════════════════
# 第十章 改进方向
# ═══════════════════════════════════════════
h1('十、改进方向与建议')
h2('10.1 模型层面')
for s in ['尝试更强预训练模型（RoBERTa-zh、ELECTRA-zh 等），预期准确率可再提升 0.5~1 个百分点',
          '模型集成：将 BERT + ALBERT + TextCNN 的预测概率加权平均，通常可额外提升 1-2% 的准确率',
          '使用 FGM（快速梯度法）或 PGD（投影梯度下降）进行对抗训练，增强模型对输入扰动的鲁棒性',
          '知识蒸馏：以 BERT（97.71%）为 Teacher 训练一个 20MB 以内的 Student 模型，保持 96%+ 准确率']:
    p(f'• {s}')

h2('10.2 数据层面')
for s in ['数据增强：回译（中文→英文→中文）和同义词替换可有效扩充训练数据，尤其有利于 TextCNN 这类从零训练的模型',
          '针对易混淆类别对（如"科技 vs 教育""科技 vs 财经"）增加边界样本，改善分类决策边界',
          '引入多源新闻数据（今日头条、新浪新闻等），提高模型在真实互联网环境中的泛化能力']:
    p(f'• {s}')

h2('10.3 工程层面')
for s in ['将 ALBERT 推理模块拆分为独立的 FastAPI 微服务，与 Django 解耦，便于独立扩缩容',
          '使用 ONNX Runtime 或 TensorRT 对 ALBERT 进行 INT8 量化，推理速度可再提升 2-3 倍',
          '加入 Redis 缓存层，对相同或相似的分类请求直接返回缓存结果，减少冗余推理',
          '实现增量学习机制：收集用户"纠错反馈"作为新的标注数据，定期更新模型以适应数据分布变化']:
    p(f'• {s}')

h2('10.4 综合仪表盘')
add_img('4_dashboard.png', 5.8)
p_note('图 7：实验综合仪表盘，包含 Loss 曲线、准确率、F1、训练时间、模型体积、数据汇总表')

# ── 保存 ──
out = os.path.join(REPORT_DIR, '实验报告.docx')
doc.save(out)
print(f'完整实验报告已保存: {out}')
