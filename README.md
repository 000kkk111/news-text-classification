# 基于 Transformer 的中文新闻文本分类

一个完整的中文新闻文本分类项目，涵盖**数据爬取 → 清洗 → 预处理 → 模型训练 → 可视化 → Web 应用**全流程。

使用 **BERT / ALBERT** 等 Transformer 预训练模型，并对比传统机器学习模型（逻辑回归、SVM 等），在 THUCNews 新闻数据集上完成 10 类新闻自动分类，最终封装为 Django Web 应用提供单条 / 批量在线分类。

## 主要功能

- 🕷️ **新闻爬虫**：从中国新闻网按类别批量抓取新闻数据（[spider.py](Transormer_demo/spider.py)）
- 🧹 **数据清洗与预处理**：分词、去停用词、平衡采样、划分训练/验证/测试集
- 🤖 **模型训练**：
  - 传统模型：TF-IDF + 逻辑回归 / SVM
  - 深度学习：BERT、ALBERT（基于 HuggingFace Transformers）
- 📊 **可视化分析**：准确率、F1、训练时间、过拟合等指标图表
- 🌐 **Django Web 应用**：新闻浏览、搜索、用户系统、单条 / 批量文本分类
- 📝 **报告自动生成**：一键生成实验报告 Word 与答辩 PPT

## 目录结构

```
.
├── Transormer_demo/                  # 主项目
│   ├── manage.py                     # Django 入口
│   ├── requirements.txt              # Python 依赖
│   ├── spider.py                     # 新闻爬虫
│   ├── data_clean.py                 # 数据清洗
│   ├── import_news.py                # 新闻数据导入数据库
│   ├── news_project/                 # Django 配置
│   ├── news/                         # 新闻浏览应用
│   ├── classifier/                   # 文本分类应用（加载 ALBERT 模型）
│   ├── accounts/                     # 用户登录/注册
│   ├── static/                       # 静态资源
│   ├── model/                        # 模型训练与实验
│   │   ├── 1_data_preprocessing.py   # 数据预处理
│   │   ├── 2_traditional_models.py   # 传统模型训练与评估
│   │   ├── 3_transformer_models.py   # BERT/ALBERT 训练与评估
│   │   ├── 4_visualization.py        # 结果可视化
│   │   ├── data/                     # 数据集（需自行下载，见下文）
│   │   ├── models/                   # 训练好的模型权重（需自行训练）
│   │   ├── results/                  # 实验指标结果
│   │   ├── visualizations/           # 可视化图表
│   │   └── stopwords.txt             # 停用词表
│   └── report/                       # 报告/PPT 生成脚本
└── 数据集和预训练模型/               # 预训练模型与数据集（本地目录，不入库）
```

## 快速开始

### 1. 安装依赖

```bash
cd Transormer_demo
pip install -r requirements.txt
```

> PyTorch 建议根据自己的 CUDA 版本从 [pytorch.org](https://pytorch.org) 选择安装命令。

### 2. 准备数据集与预训练模型

由于 GitHub 不托管大文件，数据集和模型权重未包含在仓库中，请自行准备：

- **THUCNews 数据集**（`cnews`）：可前往 [THUCTC](http://thuctc.thunlp.org/) 下载，或使用 [cnews 数据集](https://github.com/gaussic/text-classification-cnn-rnn) 的版本，解压后放到 `Transormer_demo/model/data/cnews/`。
- **预训练模型**：`3_transformer_models.py` 会优先读取本地 `Transormer_demo/model/` 下的 `bert-base-chinese/` 与 `albert_chinese_base/`，若不存在则通过 HuggingFace 镜像自动下载：
  - BERT：`bert-base-chinese`
  - ALBERT：`voidful/albert_chinese_base`

### 3. 训练模型

```bash
cd Transormer_demo/model

# 1) 数据预处理
python 1_data_preprocessing.py

# 2) 传统模型训练
python 2_traditional_models.py

# 3) BERT / ALBERT 训练
python 3_transformer_models.py

# 4) 可视化
python 4_visualization.py
```

### 4. 启动 Web 应用

1. 配置数据库（默认 MySQL，见 `.env.example`）：

```bash
cd Transormer_demo
cp .env.example .env   # 按需填写数据库密码等
```

2. 初始化并启动：

```bash
python manage.py migrate
python manage.py runserver
```

访问 http://127.0.0.1:8000/ 即可使用。分类功能需要将训练好的 ALBERT 模型放到 `Transormer_demo/model/models/albert_news_classifier/`。

## 技术栈

- **深度学习**：PyTorch、HuggingFace Transformers（BERT / ALBERT）
- **传统机器学习**：scikit-learn（TF-IDF、Logistic Regression、SVM）
- **Web 框架**：Django、Django REST Framework、SimpleUI
- **数据处理**：pandas、numpy、jieba
- **可视化**：matplotlib、seaborn

## 数据集类别

体育、财经、房产、家居、教育、科技、时尚、时政、游戏、娱乐（共 10 类）。

## 许可证

[MIT](LICENSE)

## 免责声明

本项目的爬虫代码仅用于学习与研究，请遵守目标网站的 robots 协议及相关法律法规，勿用于商业用途或大规模抓取。
