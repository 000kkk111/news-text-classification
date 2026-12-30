from django.shortcuts import render, redirect
from django.contrib import messages
from .models import ClassificationResult, BatchClassification
from .model_loader import get_classifier
import pandas as pd
import io


def classify_text(request):
    """单条新闻文本分类：接收用户输入，调用预训练模型推理并持久化结果。"""
    if request.method == 'POST':
        text = request.POST.get('text', '').strip()
        if not text:
            messages.error(request, '请输入要分类的文本')
            return redirect('classify_text')

        # 使用模型分类
        classifier = get_classifier()
        result = classifier.classify(text)
        
        # 保存分类结果
        classification_result = ClassificationResult(
            user=request.user if request.user.is_authenticated else None,
            text=text,
            predicted_category=result['category'],
            confidence=result['confidence']
        )
        classification_result.save()
        
        return render(request, 'classifier/classify_result.html', {
            'text': text,
            'category': result['category'],
            'confidence': result['confidence']
        })
    
    return render(request, 'classifier/classify_text.html')


def batch_classify(request):
    """批量分类：解析上传的 CSV 文件，逐条调用模型推理并生成批量记录。"""
    if request.method == 'POST':
        if 'file' not in request.FILES:
            messages.error(request, '请选择要上传的文件')
            return redirect('batch_classify')
        
        file = request.FILES['file']
        if not file.name.endswith('.csv'):
            messages.error(request, '请上传 CSV 文件')
            return redirect('batch_classify')
        
        try:
            # 读取 CSV 文件
            df = pd.read_csv(io.StringIO(file.read().decode('utf-8')))
            if 'content' not in df.columns:
                messages.error(request, 'CSV 文件必须包含 content 列')
                return redirect('batch_classify')
            
            # 批量分类
            results = []
            success_count = 0
            classifier = get_classifier()
            for _, row in df.iterrows():
                text = str(row.get('content', '')).strip()
                if text:
                    result = classifier.classify(text)
                    results.append({
                        'text': text,
                        'category': result['category'],
                        'confidence': result['confidence']
                    })
                    success_count += 1
            
            # 保存批量分类记录
            batch_record = BatchClassification(
                user=request.user if request.user.is_authenticated else None,
                file_name=file.name,
                total_count=len(df),
                success_count=success_count
            )
            batch_record.save()
            
            return render(request, 'classifier/batch_result.html', {
                'results': results,
                'file_name': file.name,
                'total_count': len(df),
                'success_count': success_count
            })
            
        except Exception as e:
            messages.error(request, f'文件处理错误: {str(e)}')
            return redirect('batch_classify')
    
    return render(request, 'classifier/batch_classify.html')


def classification_history(request):
    """历史记录：查询当前登录用户的历史分类结果，按时间倒序展示。"""
    if not request.user.is_authenticated:
        messages.error(request, '请先登录')
        return redirect('classify_text')
    
    results = ClassificationResult.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'classifier/history.html', {'results': results})
