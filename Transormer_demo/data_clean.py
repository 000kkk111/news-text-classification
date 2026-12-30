"""新闻数据清洗脚本。

对爬虫抓取的原始新闻数据（xinwen.csv / news_data.csv）进行规范化清洗，
输出可用于后续模型训练与数据库导入的干净数据（clean.csv）。

清洗流程：
1. 去除重复行（按标题与内容联合去重）。
2. 剔除标题或内容为空的无效记录。
3. 清理文本中的 HTML 标签与多余空白字符。
4. 过滤内容过短的噪声记录。
5. 统一字段格式后写出。
"""
import os
import re

import pandas as pd

# 原始数据列名（与爬虫 spider.py 输出保持一致）
COLUMNS = ['新闻标题', '新闻内容', '新闻地址', '新闻时间', '新闻作者', '图片', '类型']

# 内容最小长度阈值，低于该长度的记录视为噪声
MIN_CONTENT_LENGTH = 20

# 匹配 HTML 标签与连续空白字符
HTML_TAG_PATTERN = re.compile(r'<[^>]+>')
WHITESPACE_PATTERN = re.compile(r'\s+')


def clean_text(text):
    """清理单条文本：去除 HTML 标签、折叠空白、去除首尾空格。

    :param text: 原始文本
    :return: 清洗后的文本
    """
    if not isinstance(text, str):
        return ''
    text = HTML_TAG_PATTERN.sub('', text)
    text = WHITESPACE_PATTERN.sub(' ', text)
    return text.strip()


def clean_news(input_file, output_file):
    """执行完整的数据清洗流程。

    :param input_file: 原始数据文件路径
    :param output_file: 清洗后输出文件路径
    """
    df = pd.read_csv(input_file, names=COLUMNS)

    # 1. 去除重复
    df = df.drop_duplicates(subset=['新闻标题', '新闻内容'])

    # 2. 剔除关键字段为空的记录
    df = df.dropna(subset=['新闻内容'])
    df = df[df['新闻内容'].astype(str).str.strip() != '']

    # 3. 清理文本内容
    df['新闻标题'] = df['新闻标题'].apply(clean_text)
    df['新闻内容'] = df['新闻内容'].apply(clean_text)

    # 4. 过滤内容过短的噪声记录
    df = df[df['新闻内容'].str.len() >= MIN_CONTENT_LENGTH]

    # 5. 重新编号并写出
    df = df.reset_index(drop=True)
    df.to_csv(output_file, index=False)

    print(f"清洗完成：{len(df)} 条有效记录 -> {output_file}")


if __name__ == '__main__':
    base_dir = os.path.dirname(os.path.abspath(__file__))
    input_path = os.path.join(base_dir, 'xinwen.csv')
    output_path = os.path.join(base_dir, 'clean.csv')
    clean_news(input_path, output_path)
