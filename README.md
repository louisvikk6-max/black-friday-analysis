# Black Friday 销售数据分析项目 | Black Friday Sales Data Analysis 📊

[中文](#中文) | [English](#english)

---

<a name="中文"></a>
## 🇨🇳 中文版

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

一个全面的黑色星期五销售数据分析项目，包含探索性数据分析、机器学习建模、用户聚类、推荐系统和关联规则挖掘等功能。

### 📖 项目简介

本项目对黑色星期五零售数据进行深度分析，涵盖：

- **探索性数据分析 (EDA)** - 全面的数据可视化和统计分析
- **用户聚类** - K-means聚类识别用户群体
- **多任务分类** - 预测用户性别、年龄组和婚姻状况
- **关联规则挖掘** - Apriori算法发现产品关联
- **推荐系统** - 基于协同过滤的产品推荐
- **模型可解释性** - SHAP值分析特征重要性
- **用户价值分析** - RFM模型的用户分层

### 📊 数据来源

数据集来自 Kaggle：
- **数据集**: [Black Friday Dataset](https://www.kaggle.com/datasets/sdolezel/black-friday)
- **样本数量**: 233,599 条交易记录
- **用户数**: 5,891 个独立用户
- **产品数**: 3,491 个产品

#### 数据特征

| 特征 | 描述 |
|------|------|
| User_ID | 用户唯一标识 |
| Product_ID | 产品唯一标识 |
| Gender | 用户性别 (M/F) |
| Age | 年龄组 (0-17, 18-25, 26-35, 36-45, 46-50, 51-55, 55+) |
| Occupation | 职业代码 (0-20) |
| City_Category | 城市类别 (A/B/C) |
| Stay_In_Current_City_Years | 在当前城市居住年限 |
| Marital_Status | 婚姻状况 (0/1) |
| Product_Category_1/2/3 | 产品类别 |

### 🚀 快速开始

#### 环境要求

- Python 3.8+
- 8GB+ RAM (推荐)
- Windows/Linux/MacOS

#### 安装步骤

1. **克隆项目**
```bash
git clone https://github.com/louisvikk6-max/black-friday-analysis.git
cd black-friday-analysis
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **下载数据**
   - 从 [Kaggle](https://www.kaggle.com/datasets/sdolezel/black-friday) 下载数据集
   - 将 `test.csv` 放在 `data/` 目录

4. **运行分析**
```bash
# 使用命令行参数指定数据文件路径
python black_friday_analysis.py data/test.csv

# 或使用快速启动脚本
# Windows
quick_start.bat

# Linux/Mac
chmod +x quick_start.sh
./quick_start.sh
```

### 📈 项目特色

#### ✨ 核心功能

- **智能日志系统** - 实时控制台输出 + 文件日志
- **灵活配置** - 集中管理所有参数
- **高性能模型** - XGBoost 92.74%性别预测准确率
- **丰富可视化** - 13个交互式HTML图表
- **完整流程** - 从数据加载到业务洞察

#### 🎯 模型性能

| 任务 | 最佳模型 | 准确率 | 训练时间 |
|------|----------|--------|----------|
| 性别预测 | XGBoost | 92.74% | 2.32秒 |
| 年龄预测 | XGBoost | 88.76% | 9.24秒 |
| 婚姻状况 | Random Forest | 91.20% | 5.82秒 |

### 📂 项目结构

```
black-friday-analysis/
│
├── black_friday_analysis.py    # 主程序
├── requirements.txt             # 依赖包列表
├── README.md                    # 项目说明（双语）
├── LICENSE                      # MIT开源协议
├── .gitignore                  # Git忽略文件
│
├── saved_models/               # 保存的模型
├── data/                       # 数据文件
└── outputs/                    # 输出文件
```

### 🛠️ 技术栈

- **数据处理**: pandas, numpy
- **可视化**: plotly, matplotlib, seaborn
- **机器学习**: scikit-learn, xgboost, lightgbm, catboost
- **关联规则**: mlxtend
- **可解释性**: shap

### 📊 分析结果示例

#### 用户画像
- **男性占比**: 75.25%
- **主力年龄组**: 26-35岁
- **已婚用户**: 41.01%

#### 用户价值分层
| 分层 | 用户数 | 平均购买频率 | 产品多样性 |
|------|--------|--------------|------------|
| 超高价值 | 1,618 | 94.95 | 11.07 |
| 高价值 | 790 | 37.19 | 7.77 |
| 中等价值 | 1,513 | 21.89 | 5.84 |
| 低价值 | 1,970 | 8.87 | 3.62 |

### 📖 文档

- [贡献指南](CONTRIBUTING.md)
- [更新日志](CHANGELOG.md)
- [配置说明](config_example.py)
- [GitHub上传指南](GITHUB_UPLOAD_GUIDE.md)

### 🤝 贡献

欢迎贡献！请查看 [贡献指南](CONTRIBUTING.md)。

### 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

### 👨‍💻 作者

louisvikk6-max - [@louisvikk6-max](https://github.com/louisvikk6-max)

### 🙏 致谢

- 数据集提供: [Kaggle - Black Friday Dataset](https://www.kaggle.com/datasets/sdolezel/black-friday)
- 感谢所有开源库的贡献者

---

<a name="english"></a>
## 🇺🇸 English Version

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Active-success)

A comprehensive Black Friday sales data analysis project featuring EDA, machine learning, clustering, recommendation systems, and association rule mining.

### 📖 Project Overview

This project provides in-depth analysis of Black Friday retail data, including:

- **Exploratory Data Analysis (EDA)** - Comprehensive data visualization and statistical analysis
- **User Clustering** - K-means clustering for customer segmentation
- **Multi-task Classification** - Predicting gender, age group, and marital status
- **Association Rule Mining** - Apriori algorithm for product associations
- **Recommendation System** - Collaborative filtering-based product recommendations
- **Model Interpretability** - SHAP value analysis for feature importance
- **Customer Value Analysis** - RFM-based customer segmentation

### 📊 Data Source

Dataset from Kaggle:
- **Dataset**: [Black Friday Dataset](https://www.kaggle.com/datasets/sdolezel/black-friday)
- **Records**: 233,599 transactions
- **Users**: 5,891 unique users
- **Products**: 3,491 unique products

#### Data Features

| Feature | Description |
|---------|-------------|
| User_ID | Unique user identifier |
| Product_ID | Unique product identifier |
| Gender | User gender (M/F) |
| Age | Age group (0-17, 18-25, 26-35, 36-45, 46-50, 51-55, 55+) |
| Occupation | Occupation code (0-20) |
| City_Category | City category (A/B/C) |
| Stay_In_Current_City_Years | Years in current city |
| Marital_Status | Marital status (0/1) |
| Product_Category_1/2/3 | Product categories |

### 🚀 Quick Start

#### Requirements

- Python 3.8+
- 8GB+ RAM (recommended)
- Windows/Linux/MacOS

#### Installation

1. **Clone the repository**
```bash
git clone https://github.com/louisvikk6-max/black-friday-analysis.git
cd black-friday-analysis
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Download data**
   - Download dataset from [Kaggle](https://www.kaggle.com/datasets/sdolezel/black-friday)
   - Place `test.csv` in the `data/` directory

4. **Run analysis**
```bash
# Specify data file path via command line
python black_friday_analysis.py data/test.csv

# Or use quick start script
# Windows
quick_start.bat

# Linux/Mac
chmod +x quick_start.sh
./quick_start.sh
```

### 📈 Key Features

#### ✨ Core Capabilities

- **Smart Logging System** - Real-time console + file logging
- **Flexible Configuration** - Centralized parameter management
- **High-Performance Models** - 92.74% gender prediction accuracy with XGBoost
- **Rich Visualizations** - 13 interactive HTML charts
- **Complete Pipeline** - From data loading to business insights

#### 🎯 Model Performance

| Task | Best Model | Accuracy | Training Time |
|------|------------|----------|---------------|
| Gender Prediction | XGBoost | 92.74% | 2.32s |
| Age Prediction | XGBoost | 88.76% | 9.24s |
| Marital Status | Random Forest | 91.20% | 5.82s |

### 📂 Project Structure

```
black-friday-analysis/
│
├── black_friday_analysis.py    # Main program
├── requirements.txt             # Dependencies
├── README.md                    # Documentation (Bilingual)
├── LICENSE                      # MIT License
├── .gitignore                  # Git ignore rules
│
├── saved_models/               # Saved models
├── data/                       # Data files
└── outputs/                    # Output files
```

### 🛠️ Tech Stack

- **Data Processing**: pandas, numpy
- **Visualization**: plotly, matplotlib, seaborn
- **Machine Learning**: scikit-learn, xgboost, lightgbm, catboost
- **Association Rules**: mlxtend
- **Interpretability**: shap

### 📊 Analysis Results

#### User Profile
- **Male Ratio**: 75.25%
- **Main Age Group**: 26-35 years
- **Married Users**: 41.01%

#### Customer Segmentation
| Segment | Users | Avg Frequency | Diversity |
|---------|-------|---------------|-----------|
| Ultra-High Value | 1,618 | 94.95 | 11.07 |
| High Value | 790 | 37.19 | 7.77 |
| Medium Value | 1,513 | 21.89 | 5.84 |
| Low Value | 1,970 | 8.87 | 3.62 |

### 📖 Documentation

- [Contributing Guide](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
- [Configuration Guide](config_example.py)
- [GitHub Upload Guide](GITHUB_UPLOAD_GUIDE.md)

### 🤝 Contributing

Contributions are welcome! Please check the [Contributing Guide](CONTRIBUTING.md).

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details

### 👨‍💻 Author

louisvikk6-max - [@louisvikk6-max](https://github.com/louisvikk6-max)

### 🙏 Acknowledgments

- Dataset: [Kaggle - Black Friday Dataset](https://www.kaggle.com/datasets/sdolezel/black-friday)
- Thanks to all open-source contributors

---

⭐ **If you find this project helpful, please give it a star!** | **如果这个项目对你有帮助，请给个Star！**
