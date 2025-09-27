#!/usr/bin/env python3
"""
一键构建macOS应用 - 超简单版本
适用于当前新版本的代码
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def main():
    print("🍎 一键构建macOS应用")
    print("=" * 40)
    
    app_name = "LinkenSphereAppleBrowser"
    
    # 检查必需文件
    required_files = [
        "simple_linken_gui.py",
        "linken_sphere_playwright_browser.py", 
        "linken_sphere_api.py"
    ]
    
    print("🔍 检查文件...")
    for file in required_files:
        if not os.path.exists(file):
            print(f"❌ 缺少文件: {file}")
            return False
        print(f"✅ {file}")
    
    # 检查PyInstaller
    try:
        import PyInstaller
        print(f"✅ PyInstaller已安装")
    except ImportError:
        print("📦 安装PyInstaller...")
        subprocess.run([sys.executable, "-m", "pip", "install", "PyInstaller"], check=True)
    
    # 清理旧构建
    if os.path.exists("dist"):
        shutil.rmtree("dist")
    if os.path.exists("build"):
        shutil.rmtree("build")
    
    print("🔨 开始构建...")
    
    # 构建命令
    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--onefile",
        "--windowed", 
        "--name", app_name,
        "--clean"
    ]
    
    # 添加图标
    if os.path.exists("app_icon.icns"):
        cmd.extend(["--icon", "app_icon.icns"])
    elif os.path.exists("app_icon.png"):
        cmd.extend(["--icon", "app_icon.png"])
    
    # 添加数据文件
    data_files = [
        "linken_sphere_playwright_browser.py",
        "linken_sphere_api.py"
    ]
    
    for file in data_files:
        if os.path.exists(file):
            cmd.extend(["--add-data", f"{file}:."])
    
    # 添加配置文件
    if os.path.exists("linken_sphere_config.json"):
        cmd.extend(["--add-data", "linken_sphere_config.json:."])
    
    # 添加隐藏导入
    hidden_imports = [
        "tkinter", "tkinter.ttk", "tkinter.messagebox", "tkinter.filedialog",
        "requests", "json", "threading", "asyncio", "pathlib"
    ]
    
    for module in hidden_imports:
        cmd.extend(["--hidden-import", module])
    
    # 添加主脚本
    cmd.append("simple_linken_gui.py")
    
    try:
        # 执行构建
        subprocess.run(cmd, check=True)
        
        # 检查结果
        app_path = f"dist/{app_name}"
        app_bundle = f"dist/{app_name}.app"
        
        if os.path.exists(app_bundle):
            print(f"✅ 应用包构建成功: {app_bundle}")
            size = get_dir_size(app_bundle) / (1024*1024)
            print(f"📦 大小: {size:.1f} MB")
            
            # 设置权限
            executable = f"{app_bundle}/Contents/MacOS/{app_name}"
            if os.path.exists(executable):
                os.chmod(executable, 0o755)
            
        elif os.path.exists(app_path):
            print(f"✅ 可执行文件构建成功: {app_path}")
            size = os.path.getsize(app_path) / (1024*1024)
            print(f"📦 大小: {size:.1f} MB")
            
            # 设置权限
            os.chmod(app_path, 0o755)
        
        # 创建使用说明
        create_readme()
        
        print("\n🎉 构建完成!")
        print("📁 输出目录: dist/")
        print("\n📋 生成的文件:")
        
        if os.path.exists("dist"):
            for item in os.listdir("dist"):
                item_path = os.path.join("dist", item)
                if os.path.isfile(item_path):
                    size = os.path.getsize(item_path) / (1024*1024)
                    print(f"  📄 {item} ({size:.1f} MB)")
                elif os.path.isdir(item_path):
                    size = get_dir_size(item_path) / (1024*1024)
                    print(f"  📁 {item}/ ({size:.1f} MB)")
        
        print(f"\n🚀 运行方法:")
        if os.path.exists(app_bundle):
            print(f"  双击: {app_bundle}")
            print(f"  命令行: open {app_bundle}")
        if os.path.exists(app_path):
            print(f"  命令行: ./{app_path}")
        
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ 构建失败: {e}")
        return False

def get_dir_size(path):
    """获取目录大小"""
    total = 0
    for dirpath, dirnames, filenames in os.walk(path):
        for filename in filenames:
            filepath = os.path.join(dirpath, filename)
            if os.path.exists(filepath):
                total += os.path.getsize(filepath)
    return total

def create_readme():
    """创建使用说明"""
    readme = """# LinkenSphere Apple Browser - macOS版本

## 🚀 使用方法

### 如果是应用包 (.app):
1. 双击 LinkenSphereAppleBrowser.app 启动
2. 或拖拽到 Applications 文件夹后从 Launchpad 启动

### 如果是可执行文件:
1. 在终端中运行: ./LinkenSphereAppleBrowser
2. 或双击文件直接运行

## 🔧 如果遇到安全提示:
右键点击应用 → 选择"打开" → 点击"打开"

## ✨ 新功能:
- ✅ 删除了"使用现有浏览器窗口"选项，界面更简洁
- ✅ 会话选择支持实时搜索功能
- ✅ 会话选择支持多种排序方式（名称、状态、代理）
- ✅ 修复了多线程调试端口冲突问题
- ✅ 优化了会话启动和管理逻辑

## 📋 系统要求:
- macOS 10.14 或更高版本
- 支持 Intel 和 Apple Silicon 处理器

构建时间: """ + subprocess.run(['date'], capture_output=True, text=True).stdout.strip()
    
    with open("dist/README.txt", "w", encoding="utf-8") as f:
        f.write(readme)
    
    print("📖 创建使用说明: dist/README.txt")

if __name__ == "__main__":
    success = main()
    if success:
        print("\n🎯 构建成功！现在可以分发 dist/ 目录中的文件给用户了。")
    else:
        print("\n❌ 构建失败，请检查错误信息。")
    
    sys.exit(0 if success else 1)
