# 快速开始指南 | Quick Start Guide

[中文](#中文) | [English](#english)

---

<a name="中文"></a>
## 🇨🇳 中文版

### ⚡ 快速开始（30秒）

```bash
# 1. 克隆项目
git clone https://github.com/louisvikk6-max/black-friday-analysis.git
cd black-friday-analysis

# 2. 安装依赖
pip install -r requirements.txt

# 3. 下载数据（从Kaggle）
# 将test.csv放到data/目录

# 4. 运行分析
python black_friday_analysis.py data/test.csv
```

### 📊 会得到什么？

- ✅ **13个HTML可视化图表** - 可在浏览器中打开
- ✅ **2个SHAP分析图表** - PNG格式
- ✅ **3个训练好的模型** - 保存在saved_models/
- ✅ **完整分析日志** - analysis.log文件

### 🎯 分析内容

| 模块 | 内容 | 文件输出 |
|-----|------|---------|
| 数据探索 | 性别、年龄、城市分布 | 5个HTML图表 |
| 用户聚类 | K-means聚类分析 | 2个HTML图表 |
| 模型训练 | 性别/年龄/婚姻状况预测 | 3个混淆矩阵 |
| 关联规则 | 产品关联分析 | 1个交互图表 |
| 推荐系统 | 协同过滤推荐 | 控制台输出 |
| 用户价值 | RFM分层分析 | 2个HTML图表 |

### ⚙️ 自定义配置

编辑 `black_friday_analysis.py` 中的 `AnalysisConfig` 类：

```python
class AnalysisConfig:
    N_ESTIMATORS = 100          # 模型树的数量
    CROSS_VAL_FOLDS = 5         # 交叉验证折数
    APRIORI_MIN_SUPPORT = 0.01  # 关联规则最小支持度
    # 更多配置...
```

### 📖 详细文档

- [完整文档](README.md) - 项目详细说明
- [配置说明](config_example.py) - 参数详解
- [贡献指南](CONTRIBUTING.md) - 如何贡献
- [上传指南](GITHUB_UPLOAD_GUIDE.md) - GitHub上传

### 💡 小贴士

- **运行时间**: 约1-2分钟
- **内存需求**: 建议8GB+
- **查看日志**: `tail -f analysis.log` (Linux/Mac) 或 `Get-Content analysis.log -Wait` (Windows)
- **模型预测**: 查看 `saved_models/` 目录

---

<a name="english"></a>
## 🇺🇸 English Version

### ⚡ Quick Start (30 seconds)

```bash
# 1. Clone project
git clone https://github.com/louisvikk6-max/black-friday-analysis.git
cd black-friday-analysis

# 2. Install dependencies
pip install -r requirements.txt

# 3. Download data (from Kaggle)
# Place test.csv in data/ directory

# 4. Run analysis
python black_friday_analysis.py data/test.csv
```

### 📊 What You'll Get?

- ✅ **13 HTML visualizations** - Open in browser
- ✅ **2 SHAP analysis plots** - PNG format
- ✅ **3 trained models** - Saved in saved_models/
- ✅ **Complete analysis log** - analysis.log file

### 🎯 Analysis Modules

| Module | Content | Output Files |
|--------|---------|-------------|
| Data Exploration | Gender, Age, City distribution | 5 HTML charts |
| User Clustering | K-means clustering | 2 HTML charts |
| Model Training | Gender/Age/Marital prediction | 3 confusion matrices |
| Association Rules | Product associations | 1 interactive chart |
| Recommendation | Collaborative filtering | Console output |
| User Value | RFM segmentation | 2 HTML charts |

### ⚙️ Customize Configuration

Edit `AnalysisConfig` class in `black_friday_analysis.py`:

```python
class AnalysisConfig:
    N_ESTIMATORS = 100          # Number of trees in model
    CROSS_VAL_FOLDS = 5         # Cross-validation folds
    APRIORI_MIN_SUPPORT = 0.01  # Min support for association rules
    # More configs...
```

### 📖 Detailed Documentation

- [Full Documentation](README.md) - Project details
- [Configuration Guide](config_example.py) - Parameter explanations
- [Contributing Guide](CONTRIBUTING.md) - How to contribute
- [Upload Guide](GITHUB_UPLOAD_GUIDE.md) - GitHub upload

### 💡 Tips

- **Runtime**: ~1-2 minutes
- **Memory**: 8GB+ recommended
- **View logs**: `tail -f analysis.log` (Linux/Mac) or `Get-Content analysis.log -Wait` (Windows)
- **Model prediction**: Check `saved_models/` directory

---

⭐ **祝你分析愉快！| Happy Analyzing!** ⭐
