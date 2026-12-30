# -*- coding: utf-8 -*-
"""生成答辩PPT (.pptx) - 浅色底、简洁风格"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt, Cm, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import pandas as pd

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPORT_DIR = os.path.join(BASE, 'report')
os.makedirs(REPORT_DIR, exist_ok=True)

prs = Presentation()
prs.slide_width = Inches(13.333)  # 16:9
prs.slide_height = Inches(7.5)

# ---- 颜色方案 (浅色底) ----
BG_MAIN = RGBColor(0xFA, 0xFC, 0xFF)
PRIMARY = RGBColor(0x25, 0x63, 0xEB)
PRIMARY_LIGHT = RGBColor(0xDB, 0xEA, 0xFE)
DARK = RGBColor(0x1E, 0x29, 0x3B)
GRAY = RGBColor(0x64, 0x74, 0x8B)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SUCCESS = RGBColor(0x16, 0xA3, 0x4A)
ACCENT = RGBColor(0x7C, 0x3A, 0xED)
TABLE_HEADER = RGBColor(0xF1, 0xF5, 0xF9)
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)

def add_bg(slide, color=BG_MAIN):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_deco_circle(slide, left, top, size, color=PRIMARY_LIGHT):
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.rotation = -30

def add_text_box(slide, left, top, width, height, text, font_size=18, color=DARK, bold=False, alignment=PP_ALIGN.LEFT):
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.alignment = alignment
    p.font.name = 'Microsoft YaHei'
    return txBox

def add_title_bar(slide, title_text):
    """添加标题栏和底部装饰线"""
    add_text_box(slide, Inches(0.8), Inches(0.45), Inches(11), Inches(0.7), title_text, 30, PRIMARY, True)
    # 下划线装饰
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.15), Inches(1.0), Pt(4))
    line.fill.solid()
    line.fill.fore_color.rgb = ACCENT
    line.line.fill.background()

def add_card(slide, left, top, width, height, title, content, border_color=None):
    """添加卡片"""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1.5)
    else:
        shape.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)
        shape.line.width = Pt(1)
    # Title
    add_text_box(slide, left + Inches(0.2), top + Inches(0.1), width - Inches(0.4), Inches(0.4), title, 14, PRIMARY, True)
    # Content
    add_text_box(slide, left + Inches(0.2), top + Inches(0.5), width - Inches(0.4), height - Inches(0.6), content, 12, GRAY)

def add_slide_number(slide, num, total=12):
    add_text_box(slide, Inches(12.5), Inches(7.1), Inches(0.7), Inches(0.3), f'{num}/{total}', 9, GRAY, alignment=PP_ALIGN.RIGHT)

# ========== Slide 1: 封面 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
add_bg(slide, RGBColor(0xEF, 0xF6, 0xFF))
add_deco_circle(slide, Inches(9.5), Inches(-1.5), Inches(6), PRIMARY_LIGHT)
add_deco_circle(slide, Inches(-2), Inches(4), Inches(4), RGBColor(0xF3, 0xE8, 0xFF))

add_text_box(slide, Inches(1), Inches(1.8), Inches(11), Inches(0.5), '毕业设计答辩', 18, GRAY, alignment=PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(2.5), Inches(11), Inches(1.2), '基于Transformer的\n中文新闻文本分类', 40, DARK, True, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(4.1), Inches(11), Inches(0.5), '多模型对比实验与Web应用实现', 20, GRAY, alignment=PP_ALIGN.CENTER)

# Tags
tags = [('THUCNews 数据集', PRIMARY_LIGHT, PRIMARY),
        ('10类分类', RGBColor(0xDC, 0xFC, 0xE7), SUCCESS),
        ('5模型对比', RGBColor(0xF3, 0xE8, 0xFF), ACCENT),
        ('Django Web', RGBColor(0xFF, 0xF7, 0xED), RGBColor(0xEA, 0x58, 0x0C))]
x_pos = Inches(2.8)
for tag_text, bg_c, fg_c in tags:
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(4.9), Inches(1.7), Inches(0.4))
    shape.fill.solid(); shape.fill.fore_color.rgb = bg_c; shape.line.fill.background()
    tf = shape.text_frame; tf.paragraphs[0].text = tag_text
    tf.paragraphs[0].font.size = Pt(12); tf.paragraphs[0].font.color.rgb = fg_c
    tf.paragraphs[0].font.bold = True; tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    x_pos += Inches(1.9)

add_text_box(slide, Inches(1), Inches(5.8), Inches(11), Inches(0.8),
    '实验环境：PyTorch + Transformers + Django  |  GPU: NVIDIA RTX 4060 (8GB)\n数据集：THUCNews 50,000条  |  类别：体育/财经/房产/家居/教育/科技/时尚/时政/游戏/娱乐',
    11, GRAY, alignment=PP_ALIGN.CENTER)
add_slide_number(slide, 1)

# ========== Slide 2: 目录 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '汇报提纲')

items = ['01  选题背景与数据介绍', '02  数据预处理流程', '03  模型选择与原理', '04  实验结果对比',
         '05  过拟合分析与解决方案', '06  损失函数与超参数分析', '07  Web应用系统演示', '08  总结与展望']
for i, item in enumerate(items):
    row = i // 4; col = i % 4
    x = Inches(0.8 + col * 3.0); y = Inches(1.8 + row * 2.5)
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(2.7), Inches(2.0))
    shape.fill.solid(); shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = RGBColor(0xE2, 0xE8, 0xF0); shape.line.width = Pt(1)
    add_text_box(slide, x + Inches(0.15), y + Inches(0.6), Inches(2.4), Inches(0.8), item, 16, PRIMARY, True)
add_slide_number(slide, 2)

# ========== Slide 3: 选题与数据 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '选题背景与数据介绍')

add_card(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(1.8),
    '为什么要做新闻分类？',
    '互联网每天产生海量新闻资讯，自动分类是信息检索、个性化推荐、舆情分析的基础任务。中文NLP面临分词、一词多义、语义复杂等挑战。')
add_card(slide, Inches(6.8), Inches(1.6), Inches(5.5), Inches(1.8),
    '数据来源',
    'THUCNews 中文新闻分类数据集，清华大学自然语言处理实验室整理发布，10个类别 × 5000条 = 50,000条新闻。')

# 类别标签
cats = ['体育', '财经', '房产', '家居', '教育', '科技', '时尚', '时政', '游戏', '娱乐']
cat_colors = [PRIMARY_LIGHT, RGBColor(0xDC, 0xFC, 0xE7), RGBColor(0xF3, 0xE8, 0xFF), RGBColor(0xFF, 0xF7, 0xED),
              PRIMARY_LIGHT, RGBColor(0xDC, 0xFC, 0xE7), RGBColor(0xF3, 0xE8, 0xFF), RGBColor(0xFF, 0xF7, 0xED),
              PRIMARY_LIGHT, RGBColor(0xDC, 0xFC, 0xE7)]
x_pos = Inches(0.8)
for i, (cat, cc) in enumerate(zip(cats, cat_colors)):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(3.8), Inches(1.1), Inches(0.4))
    shape.fill.solid(); shape.fill.fore_color.rgb = cc; shape.line.fill.background()
    tf = shape.text_frame; tf.paragraphs[0].text = cat
    tf.paragraphs[0].font.size = Pt(12); tf.paragraphs[0].font.color.rgb = PRIMARY
    tf.paragraphs[0].font.bold = True; tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    x_pos += Inches(1.2)

# 数据划分表
table_data = [['数据集划分', '数量', '占比'], ['训练集', '35,000', '70%'], ['验证集', '7,500', '15%'], ['测试集', '7,500', '15%']]
rows = len(table_data); cols = 3
table = slide.shapes.add_table(rows, cols, Inches(2.5), Inches(4.6), Inches(8), Inches(1.8)).table
for i, row_data in enumerate(table_data):
    for j, val in enumerate(row_data):
        cell = table.cell(i, j)
        cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(13); p.alignment = PP_ALIGN.CENTER
            p.font.color.rgb = WHITE if i == 0 else DARK
            p.font.bold = (i == 0)
        if i == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = PRIMARY
add_slide_number(slide, 3)

# ========== Slide 4: 数据预处理 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '数据预处理流程')

# 流程图
flow = ['原始数据\n65,000条', '类别平衡\n50,000条', '分层划分\n7:1.5:1.5']
x_pos = Inches(0.8)
for i, text in enumerate(flow):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(1.6), Inches(2.2), Inches(0.9))
    shape.fill.solid(); shape.fill.fore_color.rgb = PRIMARY_LIGHT; shape.line.fill.background()
    tf = shape.text_frame; tf.word_wrap = True
    tf.paragraphs[0].text = text; tf.paragraphs[0].font.size = Pt(13)
    tf.paragraphs[0].font.color.rgb = PRIMARY; tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    if i < 2:
        add_text_box(slide, x_pos + Inches(2.3), Inches(1.75), Inches(0.5), Inches(0.5), '→', 24, PRIMARY, True)
    x_pos += Inches(2.8)

# 两个路径
add_card(slide, Inches(0.8), Inches(3.0), Inches(5.5), Inches(2.8),
    '路径一：保留原始文本 → bert_processed/',
    '不做分词处理，保留完整语义\n用于 BERT / ALBERT\n预训练模型自带 WordPiece/SentencePiece 分词器\n能自动处理未分词文本')
add_card(slide, Inches(6.8), Inches(3.0), Inches(5.5), Inches(2.8),
    '路径二：jieba分词 + 去停用词 → processed/',
    'jieba精确模式分词\n过滤769行停用词表（符号+虚词）\n用于 TF-IDF / SVM / TextCNN\n传统方法依赖词袋/词向量，需要显式分词')

add_text_box(slide, Inches(0.8), Inches(6.2), Inches(11), Inches(0.6),
    '为什么两种预处理？预训练模型有自带分词器，能处理未分词文本；传统方法依赖词袋/词向量，需要显式分词和去噪。',
    12, GRAY, True)
add_slide_number(slide, 4)

# ========== Slide 5: 模型 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '模型选择与原理')

model_data = [
    ['类型', '模型', '核心原理', '参数量'],
    ['基线', 'TF-IDF + LogReg', '词频特征 + 线性分类器', '~0.5MB'],
    ['基线', 'TF-IDF + SVM', '最大间隔分类器', '~0.8MB'],
    ['深度学习', 'TextCNN', '词嵌入128d + 3/4/5-gram卷积', '~6M'],
    ['预训练', 'BERT-base', '12层Transformer + 双向自注意力', '110M'],
    ['预训练', 'ALBERT', '参数共享 + 嵌入分解', '~12M'],
]
tbl = slide.shapes.add_table(len(model_data), 4, Inches(0.8), Inches(1.6), Inches(11.5), Inches(3.5)).table
for i, row_data in enumerate(model_data):
    for j, val in enumerate(row_data):
        cell = tbl.cell(i, j); cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(12); p.alignment = PP_ALIGN.CENTER
            p.font.color.rgb = WHITE if i == 0 else DARK
            p.font.bold = (i == 0)
        if i == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = PRIMARY

add_text_box(slide, Inches(0.8), Inches(5.5), Inches(11), Inches(1),
    '选择逻辑：基线模型建立性能参考 → TextCNN验证深度学习方法 → BERT利用预训练知识达到最优 → ALBERT以1/10体积接近BERT性能，适合Web部署',
    13, GRAY, True)
add_slide_number(slide, 5)

# ========== Slide 6: 实验结果 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '实验结果对比')

result_data = [
    ['模型', '准确率', 'F1', '训练时间', '模型大小'],
    ['TF-IDF + LogReg', '94.11%', '94.11%', '4s', '0.5 MB'],
    ['TF-IDF + SVM', '94.05%', '94.05%', '1s', '0.8 MB'],
    ['TextCNN', '94.95%', '94.95%', '94s', '15 MB'],
    ['BERT-base ★', '97.71%', '97.71%', '21.6 min', '391 MB'],
    ['ALBERT', '97.05%', '97.05%', '6.3 min', '41 MB'],
]
tbl = slide.shapes.add_table(len(result_data), 5, Inches(0.8), Inches(1.5), Inches(11.5), Inches(3.3)).table
for i, row_data in enumerate(result_data):
    for j, val in enumerate(row_data):
        cell = tbl.cell(i, j); cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(13); p.alignment = PP_ALIGN.CENTER
            p.font.color.rgb = WHITE if i == 0 else (SUCCESS if '★' in val else DARK)
            p.font.bold = (i == 0 or '★' in val)
        if i == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = PRIMARY

# 关键指标
metrics = [('+2.8%', 'BERT 相比 TextCNN 提升'), ('1/10', 'ALBERT 体积仅为 BERT 的 1/10'), ('~1s', 'TF-IDF+SVM 训练仅需 1 秒')]
x_pos = Inches(1)
for val, label in metrics:
    add_card(slide, x_pos, Inches(5.2), Inches(3.5), Inches(1.5), val, label)
    x_pos += Inches(3.8)
add_slide_number(slide, 6)

# ========== Slide 7: Loss曲线 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '训练 Loss 曲线分析')

viz_path = os.path.join(BASE, 'model', 'visualizations', 'real_loss_curve.png')
if os.path.exists(viz_path):
    slide.shapes.add_picture(viz_path, Inches(1), Inches(1.5), Inches(7.5), Inches(4.2))

add_card(slide, Inches(8.8), Inches(1.5), Inches(3.7), Inches(2.0),
    'BERT Loss',
    '初始: 2.264 (step 50)\n最终: 0.067 (step 2150)\neval_loss: 0.0915\n收敛快速且稳定')
add_card(slide, Inches(8.8), Inches(3.8), Inches(3.7), Inches(2.0),
    'ALBERT Loss',
    '初始: 2.445 (step 50)\n最终: 0.127 (step 1050)\neval_loss: 0.1087\n参数共享影响收敛速度')
add_text_box(slide, Inches(1.5), Inches(6.0), Inches(8), Inches(0.4),
    '真实数据：每50步记录一次，共43个(BERT)+21个(ALBERT)数据点', 11, GRAY)
add_slide_number(slide, 7)

# ========== Slide 8: 过拟合分析 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '过拟合/欠拟合分析与解决方案')

fit_data = [
    ['模型', '拟合状况', '判断依据', '解决方案'],
    ['TF-IDF+LogReg', '恰好', '训/验准确率接近', 'L2正则化 (C=1.0)'],
    ['TextCNN', '轻微过拟合', '验证acc比训练低1-2%', 'Dropout 0.5 + 限词汇量'],
    ['BERT', '恰好', 'eval_loss持续下降', 'Weight Decay + Warmup'],
    ['ALBERT', '恰好', '参数共享抗过拟合', '跨层参数共享天然正则化'],
]
tbl = slide.shapes.add_table(len(fit_data), 4, Inches(0.8), Inches(1.5), Inches(11.5), Inches(2.5)).table
for i, row_data in enumerate(fit_data):
    for j, val in enumerate(row_data):
        cell = tbl.cell(i, j); cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(12); p.alignment = PP_ALIGN.CENTER
            p.font.color.rgb = WHITE if i == 0 else DARK
            p.font.bold = (i == 0)
        if i == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = PRIMARY

add_text_box(slide, Inches(0.8), Inches(4.3), Inches(11), Inches(0.4),
    '本实验采用的6种正则化手段：', 14, DARK, True)
strategies = ['Dropout(0.5) 随机丢弃神经元', 'Weight Decay(0.01) L2正则化', 'Warmup(10%) 学习率预热',
              '梯度累积(4步) 稳定梯度', '早停 加载最佳模型', '限制词汇量 防止过拟合稀有词']
x_pos = Inches(0.8)
for s in strategies:
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x_pos, Inches(4.9), Inches(1.9), Inches(0.5))
    shape.fill.solid(); shape.fill.fore_color.rgb = PRIMARY_LIGHT; shape.line.fill.background()
    tf = shape.text_frame; tf.paragraphs[0].text = s
    tf.paragraphs[0].font.size = Pt(10); tf.paragraphs[0].font.color.rgb = PRIMARY
    tf.paragraphs[0].font.bold = True; tf.paragraphs[0].alignment = PP_ALIGN.CENTER
    x_pos += Inches(2.05)

add_text_box(slide, Inches(0.8), Inches(5.8), Inches(11), Inches(0.8),
    '过拟合检测方法：① 监控训练Loss vs 验证Loss差值（差值扩大→过拟合）② 训练acc远高于验证acc时触发预警',
    12, GRAY, True)
add_slide_number(slide, 8)

# ========== Slide 9: 损失函数与超参数 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '损失函数与超参数分析')

add_card(slide, Inches(0.8), Inches(1.5), Inches(5.5), Inches(2.5),
    '损失函数：交叉熵 (Cross-Entropy)',
    'L = -Σ yᵢ log(ŷᵢ), i=1..10\n\n选择原因：\n① 多分类标准损失函数，与softmax输出配合\n② 凸函数，梯度下降有收敛保证\n③ 对错误分类惩罚大，决策边界清晰\n④ PyTorch内置数值稳定实现')

hp_data = [
    ['超参数', 'BERT', 'ALBERT', '设定原因'],
    ['学习率', '2e-5', '3e-5', '预训练微调经典值/参数共享补偿'],
    ['Batch Size', '4×4累积', '8×4累积', '受8GB显存限制'],
    ['序列长度', '512', '256', '新闻文本平均200-300字'],
    ['Epochs', '1', '1', '35K样本+预训练知识足够'],
    ['Warmup', '10%总步数', '10%总步数', '线性预热避免初期震荡'],
]
tbl = slide.shapes.add_table(len(hp_data), 4, Inches(6.8), Inches(1.5), Inches(5.7), Inches(3.3)).table
for i, row_data in enumerate(hp_data):
    for j, val in enumerate(row_data):
        cell = tbl.cell(i, j); cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(11); p.alignment = PP_ALIGN.CENTER
            p.font.color.rgb = WHITE if i == 0 else DARK
            p.font.bold = (i == 0)
        if i == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = PRIMARY

add_text_box(slide, Inches(0.8), Inches(4.5), Inches(5.5), Inches(1.5),
    '学习率的选择至关重要：\n实测 5e-5 → 收敛快但精度降0.5%\n实测 1e-5 → 收敛太慢\n2e-5 → 最优平衡', 13, DARK, True)
add_text_box(slide, Inches(0.8), Inches(6.2), Inches(11), Inches(0.4),
    '优化器：AdamW（带权重衰减的Adam）| 精度：FP16 混合精度 | 梯度累积：4步 | 正则化：Weight Decay=0.01',
    11, GRAY)
add_slide_number(slide, 9)

# ========== Slide 10: Web演示 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, 'Web 应用系统演示')

add_card(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(2.5),
    '系统架构',
    '浏览器 → Django Web Server → ALBERT 模型推理 → 返回分类结果\n浏览器 → Django → MySQL → 新闻数据\n\nALBERT (41MB) 被选定为Web推理模型：\n体积小 + 推理快 + 准确率仅低0.7%')

func_data = [
    ['功能', '说明', 'URL'],
    ['新闻浏览', '首页/列表/详情/搜索', '/ , /list/'],
    ['单条分类', '输入文本→实时返回类别+置信度', '/classify/text/'],
    ['批量分类', '上传CSV→逐行预测→下载结果', '/classify/batch/'],
    ['后台管理', '管理新闻和分类记录', '/admin/'],
]
tbl = slide.shapes.add_table(len(func_data), 3, Inches(6.8), Inches(1.6), Inches(5.7), Inches(2.5)).table
for i, row_data in enumerate(func_data):
    for j, val in enumerate(row_data):
        cell = tbl.cell(i, j); cell.text = val
        for p in cell.text_frame.paragraphs:
            p.font.size = Pt(12); p.alignment = PP_ALIGN.CENTER
            p.font.color.rgb = WHITE if i == 0 else DARK
            p.font.bold = (i == 0)
        if i == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = PRIMARY

add_text_box(slide, Inches(0.8), Inches(5.5), Inches(11), Inches(1),
    '现场演示：打开 http://127.0.0.1:8000/classify/text/ → 输入新闻文本 → 实时返回分类结果和置信度',
    14, DARK, True)
add_slide_number(slide, 10)

# ========== Slide 11: 总结 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide)
add_deco_circle(slide, Inches(10), Inches(-1), Inches(4), PRIMARY_LIGHT)
add_title_bar(slide, '总结与展望')

add_card(slide, Inches(0.8), Inches(1.6), Inches(5.5), Inches(4.0),
    '完成的工作',
    '✅ 5种模型完整对比实验\n✅ BERT 97.71% 最优准确率\n✅ ALBERT 41MB 轻量部署\n✅ 43+21个真实Loss数据点\n✅ 完整Web应用（浏览+分类）\n✅ 6张可视化图表\n✅ Word实验报告 + PPT演示文稿\n✅ 项目可从根目录直接运行')

add_card(slide, Inches(6.8), Inches(1.6), Inches(5.5), Inches(4.0),
    '改进方向',
    '🔮 RoBERTa/ELECTRA 等更强预训练模型\n🔮 模型集成（BERT+ALBERT投票）\n🔮 知识蒸馏（BERT→小模型）\n🔮 INT8量化（推理加速2-3倍）\n🔮 数据增强（回译/同义词替换）\n🔮 FastAPI 微服务化部署\n🔮 对抗训练增强鲁棒性\n🔮 增量学习支持用户反馈')
add_slide_number(slide, 11)

# ========== Slide 12: 致谢 ==========
slide = prs.slides.add_slide(prs.slide_layouts[6])
add_bg(slide, RGBColor(0xEF, 0xF6, 0xFF))
add_deco_circle(slide, Inches(9.5), Inches(1), Inches(5), PRIMARY_LIGHT)
add_deco_circle(slide, Inches(-1.5), Inches(4), Inches(3.5), RGBColor(0xF3, 0xE8, 0xFF))

add_text_box(slide, Inches(1), Inches(2.2), Inches(11), Inches(1.2), '感谢聆听', 52, PRIMARY, True, PP_ALIGN.CENTER)
add_text_box(slide, Inches(1), Inches(3.5), Inches(11), Inches(0.6), '欢迎提问与指正', 22, GRAY, alignment=PP_ALIGN.CENTER)

info = '数据集：THUCNews 中文新闻分类 | 10类 | 50,000条\n模型：TF-IDF+SVM · TextCNN · BERT · ALBERT\n技术栈：PyTorch · Transformers · Django · MySQL'
add_text_box(slide, Inches(1), Inches(5.0), Inches(11), Inches(1.2), info, 14, GRAY, alignment=PP_ALIGN.CENTER)
add_slide_number(slide, 12)

# ---- 保存 ----
output_path = os.path.join(REPORT_DIR, '答辩PPT.pptx')
prs.save(output_path)
print(f'答辩PPT已保存: {output_path}')
