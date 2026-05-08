# Global Health Alipay API Gateway

FastAPI-based API gateway for integrating Alipay AI Collect service with Global Health website (ghealthorg.com).

## 功能概述

本项目是一个API网关服务，用于将支付宝AI收的调用请求转发到Global Health网站(ghealthorg.com)现有的后端API。

## API映射关系

| 支付宝端点 | ghealthorg.com API | 功能描述 |
|-----------|-------------------|---------|
| `/api/health-report` | `/api/v1/lab-reports/interpret-text` | 实验室报告解读 |
| `/api/diet-plan` | `/api/v1/chat` | 饮食方案生成 |
| `/api/japan-medical` | `/api/v1/regenerative/treatments` | 日本医疗旅游 |
| `/api/subhealth-test` | `/api/v1/health/reports` | 亚健康评估 |
| `/api/medical-beauty` | `/api/v1/content` | 医疗美容信息 |
| `/api/sleep-assessment` | `/api/v1/chat` | 睡眠质量评估 |
| `/api/women-health` | `/api/v1/chat` | 女性健康咨询 |
| `/api/tcm-constitution` | `/api/v1/chat` | 中医体质分析 |
| `/api/vaccine-consult` | `/api/v1/chat` | 疫苗接种咨询 |
| `/api/anti-aging` | `/api/v1/regenerative/assess` | 抗衰老评估 |

## 快速开始

### 本地运行

1. **克隆仓库**
```bash
git clone https://github.com/hikaruhuimin/ghealth-alipay-api.git
cd ghealth-alipay-api
```

2. **安装依赖**
```bash
pip install -r requirements.txt
```

3. **配置环境变量**
```bash
cp .env.example .env
# 编辑 .env 文件，填入您的配置
```

4. **放置密钥文件**
```bash
# 将支付宝应用私钥放置在 支付宝AI收/app_private_key.pem
# 将支付宝公钥放置在 支付宝AI收/alipay_public_key.pem
```

5. **启动服务**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### Docker部署

```bash
docker-compose up -d
```

## 部署到Zeabur

1. **推送代码到GitHub**
```bash
git init
git add .
git commit -m "Initial commit: Alipay API Gateway"
git branch -M main
git remote add origin https://github.com/hikaruhuimin/ghealth-alipay-api.git
git push -u origin main
```

2. **Zeabur配置**
   - 访问 https://zeabur.com
   - 连接您的GitHub账号
   - 创建新项目
   - 选择 `hikaruhuimin/ghealth-alipay-api` 仓库
   - 配置环境变量

3. **部署**
   - 点击 Deploy 按钮
   - 等待部署完成
   - 获取分配的域名

## 环境变量说明

| 变量名 | 描述 | 必填 |
|--------|------|------|
| `ALIPAY_APP_ID` | 支付宝应用ID | 是 |
| `ALIPAY_PRIVATE_KEY_PATH` | 应用私钥文件路径 | 是 |
| `ALIPAY_PUBLIC_KEY_PATH` | 支付宝公钥文件路径 | 是 |
| `GHEALTH_API_BASE` | ghealthorg.com API基础URL | 是 |
| `ADMIN_KEY` | 管理面板访问密钥 | 是 |

## API文档

服务启动后，访问以下地址查看API文档：

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## License

MIT
