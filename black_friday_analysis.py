"""
Black Friday 销售数据分析（完整增强版）
包含：EDA + 聚类 + 多任务分类 + 关联规则 + 推荐系统 + SHAP + 交叉验证 + 模型持久化 + 用户价值分析
"""

import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# 可视化库
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns

# 数据处理
from sklearn.model_selection import train_test_split, cross_val_score, GridSearchCV, RandomizedSearchCV, StratifiedKFold
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, silhouette_score

# 分类模型
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier, ExtraTreesClassifier, AdaBoostClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.naive_bayes import GaussianNB
from xgboost import XGBClassifier
from lightgbm import LGBMClassifier
from catboost import CatBoostClassifier

# 聚类
from sklearn.cluster import KMeans, DBSCAN, AgglomerativeClustering
from sklearn.decomposition import PCA

# 推荐系统
from sklearn.metrics.pairwise import cosine_similarity
from scipy.sparse import csr_matrix

# 关联规则
from mlxtend.frequent_patterns import apriori, association_rules
from mlxtend.preprocessing import TransactionEncoder

# 模型持久化
import pickle
import joblib

# SHAP可解释性
import shap

import time
import os
import logging
from tqdm import tqdm
import sys


# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('analysis.log', encoding='utf-8'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


class AnalysisConfig:
    """分析配置类 - 集中管理所有可配置参数"""

    # 数据采样配置
    ASSOCIATION_SAMPLE_SIZE = 10000
    RECOMMENDATION_SAMPLE_SIZE = 50000
    SHAP_SAMPLE_SIZE = 1000
    USER_VALUE_SAMPLE_SIZE = 5000

    # 模型配置
    N_ESTIMATORS = 100
    CROSS_VAL_FOLDS = 5
    TEST_SIZE = 0.2
    RANDOM_STATE = 42

    # 聚类配置
    KMEANS_MIN_CLUSTERS = 2
    KMEANS_MAX_CLUSTERS = 11
    KMEANS_N_INIT = 10

    # 关联规则配置
    APRIORI_MIN_SUPPORT = 0.01
    ASSOCIATION_MIN_CONFIDENCE = 0.1  # 降低阈值以找到更多规则

    # 可视化配置
    TOP_N_PRODUCTS = 15
    TOP_N_RULES = 20
    TOP_N_RECOMMENDATIONS = 10

    # PCA配置
    PCA_COMPONENTS = 2

    # 文件输出配置
    MODEL_DIR = 'saved_models'
    OUTPUT_DIR = '.'


class BlackFridayAnalysis:
    """黑色星期五数据分析主类"""

    def __init__(self, file_path, config=None):
        """初始化"""
        self.file_path = file_path
        self.config = config or AnalysisConfig()
        self.df = None
        self.df_processed = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.models = {}
        self.results = {}
        self.scaler = StandardScaler()
        self.best_models = {}
        logger.info(f"初始化BlackFridayAnalysis, 数据文件: {file_path}")

    def load_data(self):
        """加载数据"""
        try:
            logger.info("=" * 60)
            logger.info("1. 加载数据中...")
            logger.info("=" * 60)
            self.df = pd.read_csv(self.file_path)
            logger.info(f"\n数据加载成功！")
            logger.info(f"数据形状: {self.df.shape}")
            logger.info(f"\n前5行数据:\n{self.df.head()}")
            logger.info(f"\n数据类型:\n{self.df.dtypes}")
            logger.info(f"\n基本统计信息:\n{self.df.describe()}")
            logger.info(f"\n缺失值统计:\n{self.df.isnull().sum()}")
            return True
        except Exception as e:
            logger.error(f"数据加载失败: {str(e)}")
            return False

    def data_preprocessing(self):
        """数据预处理"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("2. 数据预处理")
            logger.info("=" * 60)

            self.df_processed = self.df.copy()

            # 处理缺失值
            logger.info("\n处理缺失值...")
            self.df_processed['Product_Category_2'].fillna(0, inplace=True)
            self.df_processed['Product_Category_3'].fillna(0, inplace=True)

            logger.info(f"处理后的缺失值: {self.df_processed.isnull().sum().sum()}")

            # 编码分类变量
            logger.info("\n编码分类变量...")

            # 保存原始值
            self.df_processed['Gender_Original'] = self.df_processed['Gender'].copy()
            self.df_processed['Age_Original'] = self.df_processed['Age'].copy()
            self.df_processed['City_Category_Original'] = self.df_processed['City_Category'].copy()

            # Gender: F=0, M=1
            self.df_processed['Gender'] = self.df_processed['Gender'].map({'F': 0, 'M': 1})

            # Age: 转换为数值（从0开始，适配XGBoost多分类）
            age_mapping = {
                '0-17': 0,
                '18-25': 1,
                '26-35': 2,
                '36-45': 3,
                '46-50': 4,
                '51-55': 5,
                '55+': 6
            }
            self.df_processed['Age'] = self.df_processed['Age'].map(age_mapping)

            # City_Category: A=1, B=2, C=3
            city_mapping = {'A': 1, 'B': 2, 'C': 3}
            self.df_processed['City_Category'] = self.df_processed['City_Category'].map(city_mapping)

            # Stay_In_Current_City_Years: 4+ 转换为 4
            self.df_processed['Stay_In_Current_City_Years'] = self.df_processed['Stay_In_Current_City_Years'].replace('4+', '4').astype(int)

            # User_ID 和 Product_ID 进行标签编码
            le_user = LabelEncoder()
            le_product = LabelEncoder()
            self.df_processed['User_ID_Encoded'] = le_user.fit_transform(self.df_processed['User_ID'])
            self.df_processed['Product_ID_Encoded'] = le_product.fit_transform(self.df_processed['Product_ID'])

            logger.info("分类变量编码完成！")
            logger.info(f"\n处理后数据形状: {self.df_processed.shape}")

            return True

        except Exception as e:
            logger.error(f"数据预处理失败: {str(e)}")
            return False

    def exploratory_data_analysis(self):
        """探索性数据分析"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("3. 探索性数据分析 (EDA)")
            logger.info("=" * 60)

            # 1. 性别分布
            logger.info("\n生成性别分布图...")
            gender_count = self.df['Gender'].value_counts().reset_index()
            gender_count.columns = ['Gender', 'Count']
            fig1 = px.pie(
                gender_count,
                values='Count',
                names='Gender',
                title='用户性别分布'
            )
            fig1.write_html('gender_distribution.html')
            logger.info("已保存: gender_distribution.html")

            # 2. 年龄组分布
            logger.info("\n生成年龄组分布图...")
            age_count = self.df['Age'].value_counts().sort_index().reset_index()
            age_count.columns = ['Age', 'Count']
            fig2 = px.bar(
                age_count,
                x='Age',
                y='Count',
                title='用户年龄组分布',
                labels={'Age': '年龄组', 'Count': '用户数量'}
            )
            fig2.write_html('age_distribution.html')
            logger.info("已保存: age_distribution.html")

            # 3. 城市类别分布
            logger.info("\n生成城市类别分布图...")
            city_count = self.df['City_Category'].value_counts().reset_index()
            city_count.columns = ['City_Category', 'Count']
            fig3 = px.bar(
                city_count,
                x='City_Category',
                y='Count',
                title='城市类别分布',
                labels={'City_Category': '城市类别', 'Count': '用户数量'}
            )
            fig3.write_html('city_distribution.html')
            logger.info("已保存: city_distribution.html")

            # 4. 产品类别分布
            logger.info("\n生成产品类别分布图...")
            product_cat = self.df['Product_Category_1'].value_counts().head(self.config.TOP_N_PRODUCTS).reset_index()
            product_cat.columns = ['Product_Category', 'Count']
            fig4 = px.bar(
                product_cat,
                x='Product_Category',
                y='Count',
                title=f'Top {self.config.TOP_N_PRODUCTS} 热门产品类别',
                labels={'Product_Category': '产品类别', 'Count': '购买次数'}
            )
            fig4.write_html('product_category_distribution.html')
            logger.info("已保存: product_category_distribution.html")

            # 5. 相关性热力图
            logger.info("\n生成相关性热力图...")
            numeric_cols = ['Gender', 'Age', 'Occupation', 'City_Category',
                          'Stay_In_Current_City_Years', 'Marital_Status',
                          'Product_Category_1', 'Product_Category_2',
                          'Product_Category_3']

            correlation = self.df_processed[numeric_cols].corr()

            fig5 = px.imshow(
                correlation,
                text_auto='.2f',
                aspect="auto",
                title='特征相关性热力图',
                color_continuous_scale='RdBu_r'
            )
            fig5.write_html('correlation_heatmap.html')
            logger.info("已保存: correlation_heatmap.html")

            # 统计摘要
            logger.info("\n" + "-" * 60)
            logger.info("数据统计摘要:")
            logger.info(f"总用户数: {self.df['User_ID'].nunique()}")
            logger.info(f"总产品数: {self.df['Product_ID'].nunique()}")
            logger.info(f"总交易数: {len(self.df)}")
            logger.info(f"男性用户占比: {(self.df['Gender'] == 'M').sum() / len(self.df) * 100:.2f}%")
            logger.info(f"已婚用户占比: {(self.df['Marital_Status'] == 1).sum() / len(self.df) * 100:.2f}%")
            logger.info("-" * 60)

            return True

        except Exception as e:
            logger.error(f"EDA失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def clustering_analysis(self):
        """聚类分析"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("4. 用户聚类分析")
            logger.info("=" * 60)

            # 准备用户级别数据
            logger.info("\n准备用户级别特征...")
            user_features = self.df_processed.groupby('User_ID').agg({
                'Gender': 'first',
                'Age': 'first',
                'Occupation': 'first',
                'City_Category': 'first',
                'Stay_In_Current_City_Years': 'first',
                'Marital_Status': 'first',
                'Product_ID': 'count',
                'Product_Category_1': 'nunique'
            }).reset_index()

            user_features.columns = ['User_ID', 'Gender', 'Age', 'Occupation', 'City_Category',
                                    'Stay_In_Current_City_Years', 'Marital_Status',
                                    'Purchase_Count', 'Category_Diversity']

            logger.info(f"用户特征数据形状: {user_features.shape}")

            # 特征标准化
            feature_cols = ['Gender', 'Age', 'Occupation', 'City_Category',
                          'Stay_In_Current_City_Years', 'Marital_Status',
                          'Purchase_Count', 'Category_Diversity']

            X_cluster = user_features[feature_cols]
            X_cluster_scaled = StandardScaler().fit_transform(X_cluster)

            # K-means聚类
            logger.info("\n执行K-means聚类...")
            inertias = []
            silhouette_scores = []
            K_range = range(self.config.KMEANS_MIN_CLUSTERS, self.config.KMEANS_MAX_CLUSTERS)

            for k in tqdm(K_range, desc="聚类计算"):
                kmeans = KMeans(n_clusters=k, random_state=self.config.RANDOM_STATE, n_init=self.config.KMEANS_N_INIT)
                kmeans.fit(X_cluster_scaled)
                inertias.append(kmeans.inertia_)
                silhouette_scores.append(silhouette_score(X_cluster_scaled, kmeans.labels_))

            # 肘部法则图
            fig1 = make_subplots(
                rows=1, cols=2,
                subplot_titles=('肘部法则', '轮廓系数')
            )

            fig1.add_trace(
                go.Scatter(x=list(K_range), y=inertias, mode='lines+markers', name='惯性'),
                row=1, col=1
            )

            fig1.add_trace(
                go.Scatter(x=list(K_range), y=silhouette_scores, mode='lines+markers',
                          name='轮廓系数', marker_color='orange'),
                row=1, col=2
            )

            fig1.update_layout(title_text="K-means 最佳聚类数确定", showlegend=False)
            fig1.write_html('clustering_elbow.html')
            logger.info("已保存: clustering_elbow.html")

            # 选择最佳聚类数
            best_k = K_range[np.argmax(silhouette_scores)]
            logger.info(f"\n最佳聚类数: {best_k}")

            # 使用最佳K进行聚类
            kmeans_best = KMeans(n_clusters=best_k, random_state=self.config.RANDOM_STATE, n_init=self.config.KMEANS_N_INIT)
            user_features['Cluster'] = kmeans_best.fit_predict(X_cluster_scaled)

            # PCA降维可视化
            logger.info("\n生成PCA降维可视化...")
            pca = PCA(n_components=self.config.PCA_COMPONENTS)
            X_pca = pca.fit_transform(X_cluster_scaled)

            pca_df = pd.DataFrame({
                'PC1': X_pca[:, 0],
                'PC2': X_pca[:, 1],
                'Cluster': user_features['Cluster'].astype(str)
            })

            fig2 = px.scatter(
                pca_df,
                x='PC1',
                y='PC2',
                color='Cluster',
                title=f'用户聚类可视化 (K={best_k})',
                labels={'PC1': '主成分1', 'PC2': '主成分2'}
            )
            fig2.write_html('clustering_visualization.html')
            logger.info("已保存: clustering_visualization.html")

            return True

        except Exception as e:
            logger.error(f"聚类分析失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def multi_task_classification(self):
        """多任务分类：预测性别、年龄组、婚姻状况"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("5. 多任务分类")
            logger.info("=" * 60)

            feature_cols = ['Occupation', 'City_Category',
                          'Stay_In_Current_City_Years',
                          'Product_Category_1', 'Product_Category_2',
                          'Product_Category_3', 'User_ID_Encoded', 'Product_ID_Encoded']

            X = self.df_processed[feature_cols]

            # 任务1：预测性别
            logger.info("\n" + "-" * 60)
            logger.info("任务1: 预测用户性别")
            logger.info("-" * 60)
            y_gender = self.df_processed['Gender']
            self._train_classification_task(X, y_gender, 'Gender', ['Female', 'Male'])

            # 任务2：预测年龄组
            logger.info("\n" + "-" * 60)
            logger.info("任务2: 预测用户年龄组")
            logger.info("-" * 60)
            y_age = self.df_processed['Age']
            age_labels = ['0-17', '18-25', '26-35', '36-45', '46-50', '51-55', '55+']
            self._train_classification_task(X, y_age, 'Age', age_labels)

            # 任务3：预测婚姻状况
            logger.info("\n" + "-" * 60)
            logger.info("任务3: 预测婚姻状况")
            logger.info("-" * 60)
            y_marital = self.df_processed['Marital_Status']
            self._train_classification_task(X, y_marital, 'Marital_Status', ['未婚', '已婚'])

            return True

        except Exception as e:
            logger.error(f"多任务分类失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def _train_classification_task(self, X, y, task_name, class_names):
        """训练单个分类任务（带交叉验证）"""
        try:
            logger.info(f"\n样本数量: {X.shape[0]}")
            logger.info(f"类别分布:\n{y.value_counts()}")

            # 数据分割
            X_train, X_test, y_train, y_test = train_test_split(
                X, y, test_size=self.config.TEST_SIZE, random_state=self.config.RANDOM_STATE, stratify=y
            )

            # 特征标准化
            scaler = StandardScaler()
            X_train_scaled = scaler.fit_transform(X_train)
            X_test_scaled = scaler.transform(X_test)

            # 定义模型（选择几个最优的）
            models_dict = {
                'Random Forest': RandomForestClassifier(n_estimators=self.config.N_ESTIMATORS, random_state=self.config.RANDOM_STATE, n_jobs=-1),
                'XGBoost': XGBClassifier(n_estimators=self.config.N_ESTIMATORS, random_state=self.config.RANDOM_STATE, n_jobs=-1, eval_metric='logloss'),
                'LightGBM': LGBMClassifier(n_estimators=self.config.N_ESTIMATORS, random_state=self.config.RANDOM_STATE, n_jobs=-1, verbose=-1),
            }

            logger.info(f"\n训练 {len(models_dict)} 个模型（带{self.config.CROSS_VAL_FOLDS}折交叉验证）...\n")

            task_results = {}
            best_score = 0
            best_model = None
            best_model_name = None

            for idx, (name, model) in enumerate(models_dict.items(), 1):
                logger.info(f"[{idx}/{len(models_dict)}] 训练 {name}...")
                start_time = time.time()

                try:
                    # 交叉验证
                    cv = StratifiedKFold(n_splits=self.config.CROSS_VAL_FOLDS, shuffle=True, random_state=self.config.RANDOM_STATE)
                    cv_scores = cross_val_score(model, X_train, y_train, cv=cv, scoring='accuracy', n_jobs=-1)

                    # 训练最终模型
                    model.fit(X_train, y_train)
                    y_pred = model.predict(X_test)

                    # 评估
                    test_accuracy = accuracy_score(y_test, y_pred)
                    cv_mean = cv_scores.mean()
                    cv_std = cv_scores.std()
                    training_time = time.time() - start_time

                    task_results[name] = {
                        'CV_Mean': cv_mean,
                        'CV_Std': cv_std,
                        'Test_Accuracy': test_accuracy,
                        'Training_Time': training_time,
                        'Predictions': y_pred
                    }

                    logger.info(f"  CV准确率: {cv_mean:.4f} (+/- {cv_std:.4f})")
                    logger.info(f"  测试准确率: {test_accuracy:.4f}")
                    logger.info(f"  时间: {training_time:.2f}秒")

                    # 保存最佳模型
                    if test_accuracy > best_score:
                        best_score = test_accuracy
                        best_model = model
                        best_model_name = name

                except Exception as e:
                    logger.error(f"  {name} 训练失败: {str(e)}")
                    continue

            # 保存最佳模型
            if best_model is not None:
                self.best_models[task_name] = {
                    'model': best_model,
                    'scaler': scaler,
                    'model_name': best_model_name,
                    'accuracy': best_score,
                    'y_test': y_test,
                    'y_pred': task_results[best_model_name]['Predictions'],
                    'class_names': class_names
                }

                logger.info(f"\n最佳模型: {best_model_name} (准确率: {best_score:.4f})")

                # 生成混淆矩阵
                cm = confusion_matrix(y_test, task_results[best_model_name]['Predictions'])
                fig = px.imshow(
                    cm,
                    text_auto=True,
                    labels=dict(x="预测类别", y="真实类别", color="数量"),
                    x=class_names[:cm.shape[1]],
                    y=class_names[:cm.shape[1]],
                    title=f'{task_name} - {best_model_name} 混淆矩阵',
                    color_continuous_scale='Blues'
                )
                fig.write_html(f'confusion_matrix_{task_name}.html')
                logger.info(f"已保存: confusion_matrix_{task_name}.html")

            return True

        except Exception as e:
            logger.error(f"任务 {task_name} 训练失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def association_rules_mining(self):
        """产品关联规则挖掘"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("6. 产品关联规则分析")
            logger.info("=" * 60)

            # 准备购物篮数据
            logger.info("\n准备购物篮数据...")

            # 按用户分组，获取每个用户购买的产品列表
            user_products = self.df_processed.groupby('User_ID')['Product_ID'].apply(list).values

            # 限制数据量（取前N个用户的交易）
            user_products_sample = user_products[:self.config.ASSOCIATION_SAMPLE_SIZE]

            # 使用TransactionEncoder
            te = TransactionEncoder()
            te_ary = te.fit(user_products_sample).transform(user_products_sample)
            basket_df = pd.DataFrame(te_ary, columns=te.columns_)

            logger.info(f"购物篮数据形状: {basket_df.shape}")

            # 使用Apriori算法
            logger.info("\n执行Apriori算法（这可能需要30-60秒）...")
            frequent_itemsets = apriori(basket_df, min_support=self.config.APRIORI_MIN_SUPPORT, use_colnames=True)

            if len(frequent_itemsets) > 0:
                logger.info(f"找到 {len(frequent_itemsets)} 个频繁项集")

                # 生成关联规则
                logger.info("\n生成关联规则...")
                rules = association_rules(frequent_itemsets, metric="confidence", min_threshold=self.config.ASSOCIATION_MIN_CONFIDENCE)

                if len(rules) > 0:
                    # 按lift排序
                    rules = rules.sort_values('lift', ascending=False)

                    logger.info(f"\n找到 {len(rules)} 条关联规则")
                    logger.info("\nTop 10 关联规则:")
                    logger.info(rules[['antecedents', 'consequents', 'support', 'confidence', 'lift']].head(10).to_string())

                    # 可视化 - 转换frozenset为字符串
                    rules_top = rules.head(self.config.TOP_N_RULES).copy()

                    # 将frozenset转换为可读的字符串格式
                    rules_top['antecedents_str'] = rules_top['antecedents'].apply(lambda x: ', '.join(list(x)))
                    rules_top['consequents_str'] = rules_top['consequents'].apply(lambda x: ', '.join(list(x)))
                    rules_top['rule'] = rules_top['antecedents_str'] + ' → ' + rules_top['consequents_str']

                    fig = px.scatter(
                        rules_top,
                        x='support',
                        y='confidence',
                        size='lift',
                        color='lift',
                        title='产品关联规则可视化',
                        labels={'support': '支持度', 'confidence': '置信度', 'lift': '提升度'},
                        hover_data=['rule']
                    )
                    fig.write_html('association_rules.html')
                    logger.info("已保存: association_rules.html")
                else:
                    logger.info("未找到满足条件的关联规则")
            else:
                logger.info("未找到频繁项集，可能需要降低min_support")

            return True

        except Exception as e:
            logger.error(f"关联规则分析失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def recommendation_system(self):
        """产品推荐系统（基于协同过滤）"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("7. 产品推荐系统")
            logger.info("=" * 60)

            # 创建用户-产品矩阵
            logger.info("\n构建用户-产品交互矩阵...")

            # 采样减少数据量
            df_sample = self.df_processed.sample(n=min(self.config.RECOMMENDATION_SAMPLE_SIZE, len(self.df_processed)), random_state=self.config.RANDOM_STATE)

            user_product = df_sample.groupby(['User_ID', 'Product_ID']).size().reset_index(name='count')

            # 创建稀疏矩阵
            user_product_matrix = user_product.pivot_table(
                index='User_ID',
                columns='Product_ID',
                values='count',
                fill_value=0
            )

            logger.info(f"用户-产品矩阵形状: {user_product_matrix.shape}")

            # 基于用户的协同过滤
            logger.info("\n计算用户相似度...")
            user_similarity = cosine_similarity(user_product_matrix)
            user_similarity_df = pd.DataFrame(
                user_similarity,
                index=user_product_matrix.index,
                columns=user_product_matrix.index
            )

            # 为随机用户生成推荐
            sample_user = user_product_matrix.index[0]
            logger.info(f"\n为用户 {sample_user} 生成推荐...")

            # 找到相似用户
            similar_users = user_similarity_df[sample_user].sort_values(ascending=False)[1:6]
            logger.info(f"\n最相似的5个用户:")
            for user, sim in similar_users.items():
                logger.info(f"  用户 {user}: 相似度 {sim:.4f}")

            # 推荐产品（相似用户购买但该用户未购买的产品）
            user_products = set(user_product_matrix.loc[sample_user][user_product_matrix.loc[sample_user] > 0].index)

            recommendations = {}
            for similar_user in similar_users.index[:3]:
                similar_user_products = set(user_product_matrix.loc[similar_user][user_product_matrix.loc[similar_user] > 0].index)
                new_products = similar_user_products - user_products

                for product in new_products:
                    if product not in recommendations:
                        recommendations[product] = 0
                    recommendations[product] += user_similarity_df.loc[sample_user, similar_user]

            # 排序推荐
            sorted_recommendations = sorted(recommendations.items(), key=lambda x: x[1], reverse=True)[:self.config.TOP_N_RECOMMENDATIONS]

            logger.info(f"\n为用户 {sample_user} 推荐的Top {self.config.TOP_N_RECOMMENDATIONS}产品:")
            if sorted_recommendations:
                for i, (product, score) in enumerate(sorted_recommendations, 1):
                    logger.info(f"  {i}. {product} (推荐分数: {score:.4f})")
            else:
                logger.info("  该用户暂无推荐产品（可能已购买所有相似用户的产品）")

            # 基于产品的协同过滤
            logger.info("\n计算产品相似度...")
            product_similarity = cosine_similarity(user_product_matrix.T)
            product_similarity_df = pd.DataFrame(
                product_similarity,
                index=user_product_matrix.columns,
                columns=user_product_matrix.columns
            )

            # 为随机产品找相似产品
            sample_product = user_product_matrix.columns[0]
            similar_products = product_similarity_df[sample_product].sort_values(ascending=False)[1:6]

            logger.info(f"\n与产品 {sample_product} 最相似的5个产品:")
            for product, sim in similar_products.items():
                logger.info(f"  产品 {product}: 相似度 {sim:.4f}")

            return True

        except Exception as e:
            logger.error(f"推荐系统构建失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def model_interpretability(self):
        """模型可解释性分析（SHAP）"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("8. 模型可解释性分析 (SHAP)")
            logger.info("=" * 60)

            # 对性别预测任务进行SHAP分析
            if 'Gender' not in self.best_models:
                logger.info("未找到性别预测模型，跳过SHAP分析")
                return True

            logger.info("\n对性别预测模型进行SHAP分析...")

            gender_model_info = self.best_models['Gender']
            model = gender_model_info['model']

            # 准备数据（采样以加快速度）
            feature_cols = ['Occupation', 'City_Category',
                          'Stay_In_Current_City_Years',
                          'Product_Category_1', 'Product_Category_2',
                          'Product_Category_3', 'User_ID_Encoded', 'Product_ID_Encoded']

            X_sample = self.df_processed[feature_cols].sample(n=min(self.config.SHAP_SAMPLE_SIZE, len(self.df_processed)), random_state=self.config.RANDOM_STATE)

            # 创建SHAP解释器
            logger.info("\n创建SHAP解释器（可能需要几分钟）...")

            if isinstance(model, (RandomForestClassifier, XGBClassifier, LGBMClassifier)):
                explainer = shap.TreeExplainer(model)
                shap_values = explainer.shap_values(X_sample)

                # 如果是二分类，选择正类的SHAP值
                if isinstance(shap_values, list):
                    shap_values = shap_values[1]

                # Summary plot
                logger.info("\n生成SHAP summary plot...")
                plt.figure(figsize=(10, 6))
                shap.summary_plot(shap_values, X_sample, feature_names=feature_cols, show=False)
                plt.tight_layout()
                plt.savefig('shap_summary.png', dpi=150, bbox_inches='tight')
                plt.close()
                logger.info("已保存: shap_summary.png")

                # Feature importance
                logger.info("\n生成SHAP特征重要性图...")
                plt.figure(figsize=(10, 6))
                shap.summary_plot(shap_values, X_sample, feature_names=feature_cols, plot_type="bar", show=False)
                plt.tight_layout()
                plt.savefig('shap_importance.png', dpi=150, bbox_inches='tight')
                plt.close()
                logger.info("已保存: shap_importance.png")

                logger.info("\nSHAP分析完成！")
            else:
                logger.info("当前模型类型不支持TreeExplainer")

            return True

        except Exception as e:
            logger.error(f"SHAP分析失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def save_models(self):
        """模型持久化"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("9. 模型持久化")
            logger.info("=" * 60)

            # 创建模型目录
            model_dir = self.config.MODEL_DIR
            os.makedirs(model_dir, exist_ok=True)

            logger.info(f"\n保存模型到 {model_dir} 目录...")

            for task_name, model_info in self.best_models.items():
                # 保存模型
                model_path = os.path.join(model_dir, f'{task_name}_model.pkl')
                joblib.dump(model_info['model'], model_path)
                logger.info(f"已保存: {model_path}")

                # 保存scaler
                scaler_path = os.path.join(model_dir, f'{task_name}_scaler.pkl')
                joblib.dump(model_info['scaler'], scaler_path)
                logger.info(f"已保存: {scaler_path}")

            # 保存模型信息
            model_info_path = os.path.join(model_dir, 'model_info.txt')
            with open(model_info_path, 'w', encoding='utf-8') as f:
                f.write("模型信息摘要\n")
                f.write("=" * 60 + "\n\n")
                for task_name, model_info in self.best_models.items():
                    f.write(f"任务: {task_name}\n")
                    f.write(f"模型: {model_info['model_name']}\n")
                    f.write(f"准确率: {model_info['accuracy']:.4f}\n")
                    f.write("-" * 60 + "\n")

            logger.info(f"已保存: {model_info_path}")
            logger.info("\n所有模型保存完成！")

            return True

        except Exception as e:
            logger.error(f"模型保存失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def user_value_analysis(self):
        """用户价值分析（简化版RFM）"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("10. 用户价值分析")
            logger.info("=" * 60)

            # 由于没有Purchase金额，使用简化版：频率(F)和多样性(M替代)
            logger.info("\n计算用户价值指标...")

            user_value = self.df_processed.groupby('User_ID').agg({
                'Product_ID': 'count',  # 购买频率
                'Product_Category_1': 'nunique',  # 产品类别多样性
            }).reset_index()

            user_value.columns = ['User_ID', 'Frequency', 'Diversity']

            # 添加用户特征
            user_info = self.df_processed.groupby('User_ID').agg({
                'Gender': 'first',
                'Age': 'first',
                'City_Category': 'first',
                'Marital_Status': 'first'
            }).reset_index()

            user_value = user_value.merge(user_info, on='User_ID')

            # 分箱评分
            user_value['F_Score'] = pd.qcut(user_value['Frequency'], q=4, labels=[1, 2, 3, 4], duplicates='drop')
            user_value['D_Score'] = pd.qcut(user_value['Diversity'], q=4, labels=[1, 2, 3, 4], duplicates='drop')

            # 综合得分
            user_value['Value_Score'] = user_value['F_Score'].astype(int) + user_value['D_Score'].astype(int)

            # 用户分层
            user_value['User_Segment'] = pd.cut(
                user_value['Value_Score'],
                bins=[0, 3, 5, 6, 8],
                labels=['低价值', '中等价值', '高价值', '超高价值']
            )

            logger.info("\n用户分层统计:")
            logger.info(user_value['User_Segment'].value_counts())

            # 可视化
            segment_dist = user_value['User_Segment'].value_counts().reset_index()
            segment_dist.columns = ['Segment', 'Count']

            fig1 = px.pie(
                segment_dist,
                values='Count',
                names='Segment',
                title='用户价值分层分布'
            )
            fig1.write_html('user_value_segments.html')
            logger.info("已保存: user_value_segments.html")

            # 频率vs多样性散点图
            fig2 = px.scatter(
                user_value.sample(n=min(self.config.USER_VALUE_SAMPLE_SIZE, len(user_value)), random_state=self.config.RANDOM_STATE),
                x='Frequency',
                y='Diversity',
                color='User_Segment',
                title='用户价值分析 - 购买频率 vs 产品多样性',
                labels={'Frequency': '购买频率', 'Diversity': '产品多样性'},
                hover_data=['User_ID']
            )
            fig2.write_html('user_value_scatter.html')
            logger.info("已保存: user_value_scatter.html")

            # 各分层用户特征
            logger.info("\n各分层用户特征分析:")
            segment_features = user_value.groupby('User_Segment').agg({
                'Frequency': 'mean',
                'Diversity': 'mean',
                'Gender': lambda x: (x == 1).sum() / len(x),  # 男性比例
                'Marital_Status': lambda x: (x == 1).sum() / len(x)  # 已婚比例
            }).round(2)

            segment_features.columns = ['平均购买频率', '平均产品多样性', '男性比例', '已婚比例']
            logger.info(segment_features)

            return True

        except Exception as e:
            logger.error(f"用户价值分析失败: {str(e)}")
            import traceback
            traceback.print_exc()
            return False

    def business_insights(self):
        """业务洞察与建议"""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("11. 业务洞察与建议")
            logger.info("=" * 60)

            logger.info("\n【核心发现】")
            logger.info("1. 数据概况:")
            logger.info(f"   - 总用户数: {self.df['User_ID'].nunique()}")
            logger.info(f"   - 总产品数: {self.df['Product_ID'].nunique()}")
            logger.info(f"   - 总交易数: {len(self.df)}")

            logger.info("\n2. 用户画像:")
            logger.info(f"   - 男性占比: {(self.df['Gender'] == 'M').sum() / len(self.df) * 100:.1f}%")
            logger.info(f"   - 主力年龄组: {self.df['Age'].value_counts().idxmax()}")
            logger.info(f"   - 已婚用户: {(self.df['Marital_Status'] == 1).sum() / len(self.df) * 100:.1f}%")

            logger.info("\n【模型应用建议】")
            if self.best_models:
                logger.info("已训练的预测模型:")
                for task_name, model_info in self.best_models.items():
                    logger.info(f"  - {task_name}: {model_info['model_name']} (准确率: {model_info['accuracy']:.3f})")

                logger.info("\n应用场景:")
                logger.info("  1. 用户画像补全 - 预测缺失的用户特征")
                logger.info("  2. 精准营销 - 基于预测结果推送个性化内容")
                logger.info("  3. 产品推荐 - 协同过滤推荐系统")
                logger.info("  4. 关联销售 - 基于关联规则的捆绑销售")

            logger.info("\n【营销策略建议】")
            logger.info("1. 目标客群定位 - 聚焦主力用户群体")
            logger.info("2. 个性化推荐 - 利用协同过滤提升转化")
            logger.info("3. 交叉销售 - 基于关联规则推荐关联产品")
            logger.info("4. 用户分层运营 - 针对不同价值用户采用差异化策略")
            logger.info("5. 产品组合优化 - 根据购买模式调整产品组合")

            return True

        except Exception as e:
            logger.error(f"业务洞察生成失败: {str(e)}")
            return False

    def run_complete_analysis(self):
        """运行完整分析流程"""
        start_time = time.time()

        logger.info("\n" + "=" * 60)
        logger.info("BLACK FRIDAY 完整数据分析项目")
        logger.info("=" * 60)

        try:
            if not self.load_data():
                return

            if not self.data_preprocessing():
                return

            if not self.exploratory_data_analysis():
                return

            if not self.clustering_analysis():
                return

            if not self.multi_task_classification():
                return

            if not self.association_rules_mining():
                return

            if not self.recommendation_system():
                return

            if not self.model_interpretability():
                return

            if not self.save_models():
                return

            if not self.user_value_analysis():
                return

            if not self.business_insights():
                return

            logger.info("\n" + "=" * 60)
            logger.info("分析完成！")
            logger.info("=" * 60)
            logger.info("\n生成的文件:")

            # HTML文件
            html_files = [f for f in os.listdir(self.config.OUTPUT_DIR) if f.endswith('.html')]
            if html_files:
                logger.info("\nHTML可视化文件:")
                for file in sorted(html_files):
                    logger.info(f"  - {file}")

            # PNG文件
            png_files = [f for f in os.listdir(self.config.OUTPUT_DIR) if f.endswith('.png')]
            if png_files:
                logger.info("\nPNG图像文件:")
                for file in sorted(png_files):
                    logger.info(f"  - {file}")

            # 模型文件
            if os.path.exists(self.config.MODEL_DIR):
                logger.info("\n保存的模型文件:")
                for file in os.listdir(self.config.MODEL_DIR):
                    logger.info(f"  - {self.config.MODEL_DIR}/{file}")

            # 计算总执行时间
            total_time = time.time() - start_time
            minutes = int(total_time // 60)
            seconds = int(total_time % 60)

            logger.info("\n" + "=" * 60)
            logger.info(f"总执行时间: {minutes}分{seconds}秒 ({total_time:.2f}秒)")
            logger.info("=" * 60)
            logger.info("\n所有分析已完成，文件已保存！")

        except Exception as e:
            logger.error(f"\n分析过程中出现错误: {str(e)}")
            import traceback
            traceback.print_exc()


# 主函数
if __name__ == "__main__":
    # 命令行参数支持
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
    else:
        # 默认路径
        file_path = r"C:\Users\liuch\Desktop\bUbUUdUd\test.csv"
        logger.warning(f"未提供数据文件路径，使用默认路径: {file_path}")
        logger.info("使用方法: python black_friday_analysis.py <数据文件路径>")

    # 创建分析实例并运行
    analyzer = BlackFridayAnalysis(file_path)
    analyzer.run_complete_analysis()
