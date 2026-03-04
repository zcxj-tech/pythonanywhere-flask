# Flask + Vue 前后端分离项目

## 项目简介

这是一个基于Flask和Vue的前后端分离项目，主要功能是用户管理系统，包含用户的增删查操作。

## 项目结构

```
├── frontend/          # 前端Vue项目
│   ├── src/           # 前端源码
│   ├── public/        # 静态资源
│   ├── package.json   # 前端依赖配置
│   └── vite.config.js # Vite构建配置
├── mysite/            # 后端Flask项目
│   └── flask_app.py   # 后端主文件
├── static/            # 前端构建产物
│   ├── assets/        # 静态资源
│   └── index.html     # 前端入口页面
├── .gitignore         # Git忽略文件
└── README.md          # 项目说明文档
```

## 功能特性

- **系统信息测试**：查看服务器系统信息和运行状态
- **用户管理**：
  - 查看所有用户列表
  - 添加新用户
  - 删除用户

## 技术栈

- **前端**：Vue 3, Vite
- **后端**：Flask, SQLAlchemy
- **数据库**：MySQL

## 快速开始

### 1. 安装依赖

#### 前端依赖

```bash
cd frontend
npm install
```

### 2. 构建前端

```bash
cd frontend
npm run build
```

构建产物会自动生成到 `static` 目录。

### 3. 启动后端

```bash
cd mysite
flask run
```

### 4. 访问项目

打开浏览器访问：`http://localhost:5000/static/index.html`

## API接口

### 系统信息
- **GET /api/system-info**：获取系统信息和运行状态

### 用户管理
- **GET /api/users**：获取所有用户列表
- **POST /api/users**：添加新用户
  - 请求体：`{"username": "用户名", "password": "密码"}`
- **DELETE /api/users/{id}**：删除指定用户

## 注意事项

- 数据库连接配置在 `flask_app.py` 中，需要根据实际情况修改
- 项目使用MySQL数据库，需要确保数据库服务正常运行
- 前端构建产物会自动生成到 `static` 目录，不需要手动复制
