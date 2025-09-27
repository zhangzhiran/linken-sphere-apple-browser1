# LinkenSphere Apple Browser

🍎 专为macOS设计的LinkenSphere指纹浏览器自动化工具

## ✨ 主要功能

- 🔍 **会话搜索**: 实时搜索和过滤LinkenSphere会话
- 📊 **智能排序**: 按名称、状态、代理类型排序会话
- 🎯 **精准控制**: 选择特定会话进行自动化操作
- 🔄 **多线程支持**: 支持多个并发浏览器线程
- 🛡️ **资源管理**: 智能的调试端口分配和释放
- 🎨 **现代界面**: 简洁直观的用户界面

## 🚀 快速开始

### 自动构建 (推荐)

1. **GitHub Actions构建**:
   - 访问 [Actions页面](../../actions)
   - 选择 "Build macOS Distribution Package"
   - 点击 "Run workflow"
   - 等待构建完成并下载

2. **本地构建**:
   ```bash
   # 一键构建
   python3 一键构建macOS.py
   
   # 或使用完整构建脚本
   python3 create_macos_distribution.py
   ```

### 手动安装

```bash
# 安装依赖
pip install -r requirements.txt

# 运行程序
python3 simple_linken_gui.py
```

## 📦 系统要求

- **macOS**: 10.14 或更高版本
- **Python**: 3.8+ (仅开发时需要)
- **LinkenSphere**: 需要运行中的LinkenSphere实例

## 🎯 使用方法

1. **启动LinkenSphere**并确保API服务运行在端口40080
2. **运行应用程序**
3. **选择会话**:
   - 点击"选择会话"按钮
   - 使用搜索框快速查找会话
   - 选择排序方式(名称/状态/代理)
   - 点击"选择此会话"
4. **开始自动化**:
   - 配置浏览参数
   - 点击"开始"按钮
   - 监控运行状态

## 🔧 新功能亮点

### 会话管理增强
- ✅ 删除了混淆的"使用现有浏览器窗口"选项
- ✅ 新增实时搜索功能，支持按名称、UUID、代理协议搜索
- ✅ 新增多种排序方式，快速定位目标会话
- ✅ 优化了会话选择界面，支持窗口大小调整

### 多线程优化
- ✅ 修复了调试端口冲突问题
- ✅ 实现了动态端口分配机制(12345, 12346, 12347...)
- ✅ 添加了线程安全的资源管理
- ✅ 支持最多20个并发浏览器线程

### 用户体验改进
- ✅ 简化了界面设计，减少用户困惑
- ✅ 增强了错误处理和日志记录
- ✅ 优化了配置管理和保存逻辑

## 📁 项目结构

```
├── simple_linken_gui.py                    # 主程序
├── linken_sphere_playwright_browser.py     # 浏览器控制
├── linken_sphere_api.py                    # API接口
├── linken_sphere_config.json               # 配置文件
├── create_macos_distribution.py            # macOS分发构建
├── 一键构建macOS.py                        # 简化构建脚本
├── .github/workflows/                      # GitHub Actions
│   └── build-macos-only.yml               # macOS自动构建
├── app_icon.*                              # 应用图标
└── requirements.txt                        # Python依赖
```

## 🎉 构建产物

构建完成后会生成:

- **DMG安装包**: `LinkenSphereAppleBrowser-macOS.dmg`
- **分发ZIP包**: `LinkenSphereAppleBrowser-macOS-Distribution.zip`
- **应用程序**: `LinkenSphereAppleBrowser.app`

## 📖 详细文档

- [macOS构建说明](macOS构建说明.md)
- [GitHub Actions构建指南](GitHub_Actions_构建说明.md)
- [分发指南](macOS分发指南.md)

## 🤝 贡献

欢迎提交Issue和Pull Request！

## 📄 许可证

MIT License

---

🍎 **专为macOS优化，让LinkenSphere自动化更简单！**
