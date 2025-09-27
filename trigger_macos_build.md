# 触发macOS构建指南

## 🚀 如何使用GitHub Actions构建macOS程序

### 方法1: 手动触发构建 (推荐)

1. **访问Actions页面**:
   ```
   https://github.com/zhangzhiran/linken-sphere-apple-browser/actions
   ```

2. **选择工作流**:
   - 点击左侧的 "Build macOS Distribution Package"

3. **手动触发**:
   - 点击右侧的 "Run workflow" 按钮
   - 选择分支 (通常是 `main` 或 `master`)
   - 可选择是否创建GitHub Release
   - 点击绿色的 "Run workflow" 按钮

4. **等待构建完成**:
   - 构建通常需要5-10分钟
   - 可以点击正在运行的工作流查看实时日志

### 方法2: 推送代码触发

每次推送代码到 `main` 或 `master` 分支时会自动触发构建:

```bash
git add .
git commit -m "更新应用"
git push origin main
```

### 方法3: 创建版本标签触发

创建版本标签会触发构建并自动创建Release:

```bash
git tag v1.0.0
git push origin v1.0.0
```

## 📦 下载构建结果

### 从Artifacts下载 (临时文件)

构建完成后，在Actions页面的工作流运行详情中可以找到:

1. **LinkenSphereAppleBrowser-macOS-App**
   - 包含应用程序文件
   - 保存30天

2. **LinkenSphereAppleBrowser-macOS-Distribution**
   - 完整分发包
   - 包含安装脚本和说明
   - 保存30天

3. **LinkenSphereAppleBrowser-macOS-DMG**
   - DMG安装包
   - 最适合分发给用户
   - 保存30天

### 从Releases下载 (永久文件)

如果创建了Release，可以从以下地址下载:
```
https://github.com/zhangzhiran/linken-sphere-apple-browser/releases
```

Release包含:
- `LinkenSphereAppleBrowser-macOS.dmg` - DMG安装包
- `LinkenSphereAppleBrowser-macOS-Distribution.zip` - 完整分发包

## 🎯 构建产物说明

### DMG安装包 (推荐分发)
- **文件**: `LinkenSphereAppleBrowser-macOS.dmg`
- **用途**: 最适合分发给最终用户
- **使用**: 用户双击即可安装

### 分发ZIP包
- **文件**: `LinkenSphereAppleBrowser-macOS-Distribution.zip`
- **内容**: 
  - 应用程序文件
  - 自动安装脚本 (`install.sh`)
  - 用户说明文档
  - 配置文件
- **用途**: 适合需要自定义安装的场景

### 应用程序文件
- **文件**: `LinkenSphereAppleBrowser.app` 或 `LinkenSphereAppleBrowser`
- **用途**: 直接运行的应用程序
- **使用**: 可直接双击运行或拖拽到Applications

## 🔧 构建配置

当前构建配置:
- **运行环境**: `macos-latest` (通常是最新的macOS版本)
- **Python版本**: 3.10
- **架构支持**: Universal Binary (Intel + Apple Silicon)
- **依赖**: 自动安装所需的Python包
- **图标**: 自动创建ICNS格式图标

## 📋 构建步骤概览

1. **环境准备**: 设置Python和系统依赖
2. **依赖安装**: 安装PyInstaller和项目依赖
3. **图标创建**: 生成macOS应用图标
4. **应用构建**: 使用PyInstaller打包应用
5. **DMG创建**: 生成macOS安装包
6. **文件上传**: 上传构建产物到GitHub

## 🚨 故障排除

### 构建失败常见原因:

1. **缺少必需文件**:
   - 确保 `simple_linken_gui.py` 存在
   - 确保相关Python模块文件存在

2. **依赖问题**:
   - 检查 `requirements.txt` 是否正确
   - 某些依赖可能在macOS上不可用

3. **权限问题**:
   - GitHub Actions有足够权限
   - 仓库设置允许Actions运行

### 查看构建日志:

1. 进入Actions页面
2. 点击失败的工作流运行
3. 展开各个步骤查看详细日志
4. 查找错误信息和警告

## 💡 优化建议

### 加速构建:
- 使用缓存来避免重复安装依赖
- 只在必要时安装Playwright浏览器

### 提高成功率:
- 确保所有必需文件都在仓库中
- 测试本地构建后再推送
- 使用稳定的依赖版本

### 自动化发布:
- 使用语义化版本标签 (v1.0.0, v1.1.0等)
- 在Release描述中包含更新日志
- 考虑添加代码签名 (需要Apple开发者账户)

## 🎉 使用示例

完整的发布流程:

```bash
# 1. 更新代码
git add .
git commit -m "发布v1.0.0版本"

# 2. 创建版本标签
git tag v1.0.0
git push origin main
git push origin v1.0.0

# 3. 等待自动构建完成
# 4. 从Releases页面下载DMG文件
# 5. 分发给用户
```

这样，您就可以完全通过GitHub Actions自动构建可分发的macOS应用程序了！🚀
