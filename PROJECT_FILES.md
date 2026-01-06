# 项目文件总览 | Project Files Overview

## 📁 所有文件列表 | Complete File List

### 核心文件 | Core Files
- ✅ `black_friday_analysis.py` - 主程序（已优化）| Main program (optimized)
- ✅ `requirements.txt` - 依赖包列表 | Dependencies
- ✅ `.gitignore` - Git忽略规则 | Git ignore rules
- ✅ `LICENSE` - MIT开源协议 | MIT License

### 文档文件 | Documentation (中英双语 | Bilingual)
- ✅ `README.md` - 项目主文档 | Main documentation
- ✅ `CONTRIBUTING.md` - 贡献指南 | Contributing guide
- ✅ `GITHUB_UPLOAD_GUIDE.md` - 上传指南 | Upload guide
- ✅ `QUICKSTART.md` - 快速开始 | Quick start
- ✅ `CHANGELOG.md` - 更新日志 | Changelog
- ✅ `config_example.py` - 配置示例 | Config examples

### 脚本文件 | Script Files
- ✅ `quick_start.bat` - Windows快速启动 | Windows quick start
- ✅ `quick_start.sh` - Linux/Mac快速启动 | Linux/Mac quick start

### 目录结构 | Directory Structure
```
black-friday-analysis/
│
├── data/
│   └── README.md             ← 数据说明（双语）| Data guide (bilingual)
│
├── saved_models/
│   └── .gitkeep              ← 保持目录 | Keep directory
│
└── (运行后生成 | Generated after running)
    ├── *.html                ← 13个可视化图表 | 13 visualizations
    ├── *.png                 ← 2个SHAP图表 | 2 SHAP plots
    ├── analysis.log          ← 分析日志 | Analysis log
    └── saved_models/*.pkl    ← 模型文件 | Model files
```

## ✅ 上传前检查清单 | Pre-upload Checklist

### 必须修改 | Must Modify
- [x] README.md: `yourusername` → louisvikk6-max
- [x] README.md: `your.email@example.com` → Liuchenyan102938@163.com
- [x] LICENSE: `[Your Name]` → louisvikk6-max
- [x] CONTRIBUTING.md: `yourusername` → louisvikk6-max

### 快速批量替换 | Quick Batch Replace
```bash
# Windows PowerShell
$files = "README.md", "CONTRIBUTING.md", "GITHUB_UPLOAD_GUIDE.md"
foreach ($file in $files) {
    (Get-Content $file) -replace 'yourusername', 'louisvikk6-max' | Set-Content $file
    (Get-Content $file) -replace 'Your Name', 'louisvikk6-max' | Set-Content $file
}

# Linux/Mac
sed -i 's/yourusername/louisvikk6-max/g' README.md CONTRIBUTING.md GITHUB_UPLOAD_GUIDE.md
sed -i 's/Your Name/louisvikk6-max/g' LICENSE
```

## 🚀 上传步骤 | Upload Steps

### 1. 初始化Git | Initialize Git
```bash
git init
git add .
git commit -m "🎉 Initial commit: Black Friday Analysis v1.0.0"
```

### 2. 创建GitHub仓库 | Create GitHub Repo
访问 | Visit: https://github.com/new
- Repository name: `black-friday-analysis`
- Public 公开
- ❌ 不勾选 "Initialize with README" | Uncheck "Initialize with README"

### 3. 推送代码 | Push Code
```bash
git remote add origin https://github.com/louisvikk6-max/black-friday-analysis.git
git branch -M main
git push -u origin main
```

## 📊 生成的输出文件 | Generated Output Files

运行 `python black_friday_analysis.py data/test.csv` 后会生成：

### HTML可视化 | HTML Visualizations
1. `gender_distribution.html` - 性别分布 | Gender distribution
2. `age_distribution.html` - 年龄分布 | Age distribution
3. `city_distribution.html` - 城市分布 | City distribution
4. `product_category_distribution.html` - 产品类别 | Product categories
5. `correlation_heatmap.html` - 相关性热力图 | Correlation heatmap
6. `clustering_elbow.html` - 聚类肘部法则 | Clustering elbow
7. `clustering_visualization.html` - 聚类可视化 | Clustering viz
8. `confusion_matrix_Gender.html` - 性别预测混淆矩阵 | Gender confusion
9. `confusion_matrix_Age.html` - 年龄预测混淆矩阵 | Age confusion
10. `confusion_matrix_Marital_Status.html` - 婚姻预测混淆矩阵 | Marital confusion
11. `association_rules.html` - 关联规则 | Association rules
12. `user_value_segments.html` - 用户价值分层 | User segments
13. `user_value_scatter.html` - 用户价值散点图 | User value scatter

### 图像文件 | Image Files
- `shap_summary.png` - SHAP摘要图 | SHAP summary
- `shap_importance.png` - SHAP特征重要性 | SHAP importance

### 模型文件 | Model Files (saved_models/)
- `Gender_model.pkl` - 性别预测模型 | Gender model
- `Gender_scaler.pkl` - 性别特征缩放器 | Gender scaler
- `Age_model.pkl` - 年龄预测模型 | Age model
- `Age_scaler.pkl` - 年龄特征缩放器 | Age scaler
- `Marital_Status_model.pkl` - 婚姻预测模型 | Marital model
- `Marital_Status_scaler.pkl` - 婚姻特征缩放器 | Marital scaler
- `model_info.txt` - 模型信息摘要 | Model info

### 日志文件 | Log File
- `analysis.log` - 完整运行日志 | Complete run log

## 🎯 项目特点 | Project Highlights

| 特点 | 说明 | Highlight | Description |
|------|------|-----------|-------------|
| 🇨🇳🇺🇸 | 完全双语文档 | Fully Bilingual | All docs in CN & EN |
| 📊 | 13个交互图表 | 13 Interactive | HTML visualizations |
| 🤖 | 92.74%准确率 | 92.74% Accuracy | Gender prediction |
| ⚡ | 2分钟完成 | 2-min Runtime | Complete analysis |
| 📝 | 专业日志系统 | Pro Logging | Timestamped logs |
| ⚙️ | 灵活配置 | Flexible Config | Easy customization |
| 🚀 | 一键启动 | Quick Start | Batch scripts |

## 📚 文档阅读顺序 | Reading Order

### 新手 | Beginners
1. `QUICKSTART.md` - 快速上手 | Quick start
2. `README.md` - 了解项目 | Understand project
3. `GITHUB_UPLOAD_GUIDE.md` - 上传到GitHub | Upload to GitHub

### 开发者 | Developers
1. `README.md` - 项目概览 | Project overview
2. `config_example.py` - 配置参数 | Configuration
3. `CONTRIBUTING.md` - 贡献代码 | Contribute code
4. `black_friday_analysis.py` - 源代码 | Source code

## 🎉 完成！| Done!

所有文件已准备就绪，可以上传到GitHub了！
All files are ready to upload to GitHub!

**下一步 | Next Steps:**
1. ✏️ 修改个人信息 | Modify personal info
2. 🚀 上传到GitHub | Upload to GitHub
3. 🎨 美化仓库页面 | Enhance repo page
4. 📢 分享项目 | Share your project

---

**需要帮助？| Need Help?**
查看 `GITHUB_UPLOAD_GUIDE.md` 获取详细步骤
See `GITHUB_UPLOAD_GUIDE.md` for detailed steps
