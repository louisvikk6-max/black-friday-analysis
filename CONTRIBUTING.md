# 贡献指南 | Contributing Guide 🤝

[中文](#中文) | [English](#english)

---

<a name="中文"></a>
## 🇨🇳 中文版

感谢你对本项目的关注！我们欢迎任何形式的贡献。

### 如何贡献

#### 报告问题 (Bug Report)

如果你发现了bug，请：

1. 检查 [Issues](https://github.com/louisvikk6-max/black-friday-analysis/issues) 确保问题尚未被报告
2. 创建新的 Issue，包含：
   - 清晰的标题
   - 详细的问题描述
   - 复现步骤
   - 预期行为 vs 实际行为
   - 环境信息（Python版本、OS等）
   - 错误日志（如果有）

#### 提出新功能 (Feature Request)

1. 先在 Issues 中讨论你的想法
2. 说明功能的使用场景和预期效果
3. 等待维护者反馈

#### 提交代码 (Pull Request)

**1. Fork 项目**
```bash
git clone https://github.com/louisvikk6-max/black-friday-analysis.git
cd black-friday-analysis
```

**2. 创建分支**
```bash
git checkout -b feature/your-feature-name
# 或
git checkout -b fix/your-bug-fix
```

**3. 进行更改**
- 遵循现有代码风格
- 添加必要的注释
- 更新相关文档

**4. 测试**
```bash
# 确保代码能正常运行
python black_friday_analysis.py data/test.csv
```

**5. 提交更改**
```bash
git add .
git commit -m "feat: add new feature"
```

提交信息格式：
- `feat:` 新功能
- `fix:` Bug修复
- `docs:` 文档更新
- `style:` 代码格式
- `refactor:` 重构
- `perf:` 性能优化
- `test:` 测试相关

**6. 推送并创建 Pull Request**
```bash
git push origin feature/your-feature-name
```

### 代码规范

#### Python代码风格

- 遵循 [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- 使用4个空格缩进
- 函数和类添加docstring
- 变量命名使用小写+下划线

示例：
```python
def calculate_user_value(df: pd.DataFrame) -> pd.DataFrame:
    """
    计算用户价值指标

    Args:
        df: 原始数据DataFrame

    Returns:
        包含用户价值指标的DataFrame
    """
    # 实现代码
    pass
```

### 提交前检查清单

- [ ] 代码通过测试
- [ ] 添加了必要的注释
- [ ] 更新了相关文档
- [ ] 遵循代码规范
- [ ] 没有不必要的文件

### 开发环境设置

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows

# 安装依赖
pip install -r requirements.txt

# 运行测试
python black_friday_analysis.py data/test.csv
```

### 行为准则

请保持友善和尊重：
- 尊重不同观点
- 接受建设性批评
- 专注于对项目最有利的方面
- 对社区成员表示同理心

---

<a name="english"></a>
## 🇺🇸 English Version

Thank you for your interest in this project! We welcome all forms of contributions.

### How to Contribute

#### Report Bugs

If you find a bug, please:

1. Check [Issues](https://github.com/louisvikk6-max/black-friday-analysis/issues) to ensure it hasn't been reported
2. Create a new Issue including:
   - Clear title
   - Detailed description
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment info (Python version, OS, etc.)
   - Error logs (if any)

#### Feature Requests

1. Discuss your idea in Issues first
2. Explain use cases and expected outcomes
3. Wait for maintainer feedback

#### Submit Code (Pull Request)

**1. Fork the project**
```bash
git clone https://github.com/louisvikk6-max/black-friday-analysis.git
cd black-friday-analysis
```

**2. Create a branch**
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

**3. Make changes**
- Follow existing code style
- Add necessary comments
- Update relevant documentation

**4. Test**
```bash
# Ensure code runs properly
python black_friday_analysis.py data/test.csv
```

**5. Commit changes**
```bash
git add .
git commit -m "feat: add new feature"
```

Commit message format:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `style:` Code formatting
- `refactor:` Refactoring
- `perf:` Performance
- `test:` Testing

**6. Push and create Pull Request**
```bash
git push origin feature/your-feature-name
```

### Code Standards

#### Python Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use 4 spaces for indentation
- Add docstrings to functions and classes
- Use lowercase with underscores for variables

Example:
```python
def calculate_user_value(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate user value metrics

    Args:
        df: Raw data DataFrame

    Returns:
        DataFrame with user value metrics
    """
    # Implementation
    pass
```

### Pre-commit Checklist

- [ ] Code passes tests
- [ ] Added necessary comments
- [ ] Updated relevant documentation
- [ ] Follows code standards
- [ ] No unnecessary files

### Development Setup

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt

# Run tests
python black_friday_analysis.py data/test.csv
```

### Code of Conduct

Please be friendly and respectful:
- Respect different viewpoints
- Accept constructive criticism
- Focus on what's best for the project
- Show empathy to community members

---

感谢你的贡献！🎉 | Thank you for your contribution! 🎉
