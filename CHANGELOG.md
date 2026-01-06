# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-06

### Added
- 🎉 Initial release
- 📊 完整的探索性数据分析 (EDA)
  - 性别、年龄、城市分布可视化
  - 产品类别分析
  - 相关性热力图
- 🤖 多任务机器学习分类
  - 性别预测 (XGBoost, 92.74%准确率)
  - 年龄组预测 (XGBoost, 88.76%准确率)
  - 婚姻状况预测 (Random Forest, 91.20%准确率)
  - 5折交叉验证
  - 混淆矩阵可视化
- 📦 用户聚类分析
  - K-means聚类
  - 肘部法则和轮廓系数分析
  - PCA降维可视化
- 🔍 产品关联规则挖掘
  - Apriori算法
  - 支持度、置信度、提升度分析
  - 交互式可视化
- 🎯 智能推荐系统
  - 基于用户的协同过滤
  - 基于产品的协同过滤
  - 余弦相似度计算
- 🔬 模型可解释性分析
  - SHAP值分析
  - 特征重要性可视化
- 💎 用户价值分析
  - 简化版RFM模型
  - 用户分层 (低/中/高/超高价值)
  - 用户特征分析
- 📝 专业日志系统
  - 时间戳记录
  - 文件和控制台双输出
  - 详细的执行日志
- ⚙️ 灵活配置系统
  - AnalysisConfig配置类
  - 集中管理所有参数
- 🚀 命令行参数支持
  - 灵活的数据文件路径
  - 友好的使用提示
- ⏱️ 性能优化
  - tqdm进度条
  - 执行时间统计
  - 并行处理 (n_jobs=-1)
- 💾 模型持久化
  - joblib序列化
  - 模型信息记录

### Documentation
- 📖 详细的README.md
- 🤝 贡献指南 (CONTRIBUTING.md)
- 📄 MIT开源协议
- 📋 配置示例文件
- 🚀 快速启动脚本 (Windows/Linux)

### Technical
- 🐍 Python 3.8+ 支持
- 📦 13个交互式HTML可视化
- 🖼️ 2个SHAP PNG图表
- 💾 7个模型文件（自动保存）
- ⚡ 约2分钟完整分析时间

## [Unreleased]

### Planned
- [ ] 添加深度学习模型支持
- [ ] 实现增量学习
- [ ] Web界面 (Streamlit/Dash)
- [ ] RESTful API部署
- [ ] Docker容器化
- [ ] 自动化测试
- [ ] 性能基准测试
- [ ] 更多可视化选项

---

## Version Guide

格式: `[MAJOR.MINOR.PATCH]`

- **MAJOR**: 不兼容的API更改
- **MINOR**: 向后兼容的新功能
- **PATCH**: 向后兼容的bug修复

## Links

- [GitHub Repository](https://github.com/louisvikk6-max/black-friday-analysis)
- [Issue Tracker](https://github.com/louisvikk6-max/black-friday-analysis/issues)
- [Kaggle Dataset](https://www.kaggle.com/datasets/sdolezel/black-friday)
