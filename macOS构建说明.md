# macOS构建说明

## 📋 概述

本文档说明如何在macOS系统上构建 Linken Sphere Apple Browser 应用程序。

## 🛠️ 环境要求

### 系统要求
- **macOS 10.14+** (推荐 macOS 11.0+)
- **Python 3.8+** (推荐 Python 3.10+)
- **Xcode命令行工具** (用于编译和系统工具)

### 必需软件
```bash
# 安装Xcode命令行工具
xcode-select --install

# 安装Python依赖
pip install PyInstaller requests asyncio pathlib

# 可选: 安装Playwright (如果需要)
pip install playwright
playwright install
```

## 📁 文件准备

### 必需文件
确保以下文件存在于项目目录中:
- `simple_linken_gui.py` - 主程序文件
- `linken_sphere_playwright_browser.py` - 浏览器控制模块
- `linken_sphere_api.py` - API接口模块
- `build_cross_platform.py` - 构建脚本

### 图标文件
- `app_icon.icns` - macOS应用图标 (推荐)
- `app_icon.png` - 备用图标 (会自动转换为ICNS)
- `app_icon.ico` - Windows图标 (可选)

### 配置文件 (可选)
- `linken_sphere_config.json` - 应用配置
- `config.json` - 其他配置

## 🚀 构建步骤

### 方法1: 自动构建 (推荐)
```bash
# 在项目目录中运行
python build_cross_platform.py macos
```

### 方法2: 强制macOS构建
```bash
# 即使在其他系统上也构建macOS版本
python build_cross_platform.py macos
```

### 方法3: 测试构建环境
```bash
# 运行构建测试
python test_macos_build.py
```

## 📦 构建输出

### 成功构建后会生成:

#### 在原生macOS上:
- `dist/LinkenSphereAppleBrowser.app/` - macOS应用包
- `dist/LinkenSphereAppleBrowser.dmg` - DMG安装包 (如果成功创建)
- `dist/app_icon.icns` - 应用图标
- `dist/使用说明.txt` - 使用说明

#### 在其他系统上:
- `dist/LinkenSphereAppleBrowser` - 可执行文件
- `dist/launch_macos.sh` - macOS启动脚本
- `dist/app_icon.icns` - 应用图标
- `dist/使用说明.txt` - 使用说明

## 🔧 高级选项

### 自定义构建参数
编辑 `build_cross_platform.py` 中的配置:

```python
# 应用名称
self.app_name = "LinkenSphereAppleBrowser"

# 主脚本
self.script_name = "simple_linken_gui.py"

# 图标文件
self.icon_files = {
    "Darwin": "app_icon.icns"
}

# 数据文件
self.data_files = [
    "linken_sphere_playwright_browser.py",
    "linken_sphere_api.py",
    # 添加其他需要的文件
]
```

### 创建通用二进制文件 (Universal Binary)
在原生macOS上构建时，会自动创建支持Intel和Apple Silicon的通用二进制文件:
```bash
--target-arch universal2
```

## 🐛 故障排除

### 常见问题

#### 1. 图标问题
```bash
# 如果ICNS图标不存在，会自动从PNG创建
# 手动创建ICNS:
sips -s format icns app_icon.png --out app_icon.icns
```

#### 2. 权限问题
```bash
# 设置可执行权限
chmod +x dist/LinkenSphereAppleBrowser

# 或使用启动脚本
chmod +x dist/launch_macos.sh
./dist/launch_macos.sh
```

#### 3. 依赖缺失
```bash
# 检查Python包
pip list | grep -E "(PyInstaller|requests|asyncio)"

# 重新安装
pip install --upgrade PyInstaller requests
```

#### 4. DMG创建失败
```bash
# 手动创建DMG
hdiutil create -volname "LinkenSphereAppleBrowser" \
    -srcfolder dist/LinkenSphereAppleBrowser.app \
    -ov -format UDZO dist/LinkenSphereAppleBrowser.dmg
```

### 构建日志
构建过程中的详细日志会显示在终端中，包括:
- ✅ 成功步骤
- ⚠️ 警告信息  
- ❌ 错误信息

## 📱 应用分发

### 本地安装
1. 双击 `.dmg` 文件
2. 将应用拖拽到 Applications 文件夹
3. 从 Launchpad 或 Applications 启动

### 直接运行
```bash
# 运行应用包
open dist/LinkenSphereAppleBrowser.app

# 或直接运行可执行文件
./dist/LinkenSphereAppleBrowser
```

### 代码签名 (可选)
如果需要分发给其他用户:
```bash
# 需要Apple Developer账户
codesign --force --deep --sign "Developer ID Application: Your Name" \
    dist/LinkenSphereAppleBrowser.app
```

## 🔍 验证构建

### 检查应用信息
```bash
# 查看应用信息
file dist/LinkenSphereAppleBrowser

# 查看架构支持
lipo -info dist/LinkenSphereAppleBrowser.app/Contents/MacOS/LinkenSphereAppleBrowser

# 测试启动
./dist/LinkenSphereAppleBrowser --version
```

### 测试功能
1. 启动应用
2. 检查GUI界面
3. 测试基本功能
4. 验证配置加载

## 📞 支持

如果遇到构建问题:
1. 运行 `python test_macos_build.py` 检查环境
2. 查看构建日志中的错误信息
3. 确保所有依赖都已正确安装
4. 检查文件权限和路径

## 🎯 最佳实践

1. **在原生macOS上构建** - 获得最佳兼容性
2. **使用虚拟环境** - 避免依赖冲突
3. **测试多个macOS版本** - 确保兼容性
4. **创建DMG安装包** - 便于分发
5. **进行代码签名** - 提高安全性和用户信任
