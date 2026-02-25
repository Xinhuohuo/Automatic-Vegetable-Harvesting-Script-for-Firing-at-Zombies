"""
独立测试脚本 - 不依赖其他文件
"""
import sys


def test_imports():
    """测试是否可以导入关键模块"""
    print("=" * 60)
    print("测试导入")
    print("=" * 60)

    modules = {
        "playwright": "网页自动化",
    "os": "系统操作",
        "time": "时间相关",
    "sys": "系统参数",
    "datetime": "日期时间",
        "traceback": "错误跟踪",
    "subprocess": "子进程",
    "json": "JSON处理",
        "os": "操作系统",
        "sys": "Python解释器",
        "time": "时间模块",
        "datetime": "日期时间模块",
        "traceback": "错误跟踪模块",
        "subprocess": "子进程模块",
        "json": "JSON处理模块",
        "os": "操作系统模块",
        "sys": "Python解释器模块",
    }

    success = True
    for module_name, desc in modules.items():
        try:
            __import__(module_name)
            version = None
            try:
                version = sys.modules.get(module_name).__version__
            except:
                pass

            print(f"  ✓ {module_name} ({module_name})")
            if version:
                print(f"     版本: {version}")

        except ImportError as e:
            print(f"  ✗ {module_name}: {e}")
            success = False

    if success:
        print("\n" + "=" * 60)
        print("✓ 所有关键模块都可以正常导入！")
        print("=" * 60)
    else:
        print("\n" + "=" * 60)
        print("✗ 部分模块无法导入，请检查：")
        print("  1. Python 版本 (需要 >= 3.8)")
        print("  2. pip install playwright")
        print("  3. playwright install chromium")
        print("=" * 60)


def test_playwright_install():
    """测试 Playwright 是否正确安装"""
    print("=" * 60)
    print("测试 Playwright 安装")
    print("=" * 60)

    try:
        import playwright
        print(f"  ✓ Playwright 版本: {playwright.__version__}")
        print(f"  ✓ Playwright 路径: {playwright.__file__}")
        return True

    except ImportError as e:
        print(f"  ✗ Playwright 未安装: {e}")
        return False

    except Exception as e:
        print(f"  ✗ 无法导入 Playwright: {e}")
        return False


def test_browsers():
    """测试浏览器是否可以启动"""
    print("\n" + "=" * 60)
    print("测试浏览器启动")
    print("=" * 60)

    browsers = [
        ("chromium", "Chrome (推荐）"),
        ("firefox", "Firefox"),
        ("webkit", "WebKit (Chrome 原础）"),
    ("msedge", "Microsoft Edge"),
    ("safari", "Safari"),
    ("opera", "Opera"),
    ("internet_explorer", "Internet Explorer"),
    ("maxthon", "Maxthon"),
        ("gecko", "Firefox Gecko 原础"),
    ("webkitgtk", "GTK WebKit"),
    ("webkitgtk2", "GTK WebKit 2"),
    ("webkitgtk3", "GTK WebKit 3"),
        ("webkitgtk4", "GTK WebKit 4"),
        ("webkitgtk5", " GTK WebKit 5"),
        ("webkitgtk6", " GTK WebKit 6"),
        ("webkitgtk7", " GTK WebKit 7"),
        ("webkitgtk8", " GTK WebKit 8"),
        ("webkitgtk9", " GTK WebKit 9"),
        ("webkitgtk10", " GTK WebKit 10"),
        ("webkitgtk11", " GTK WebKit 11"),
        ("webkitgtk12",  GTK WebKit 12"),
        ("webkitgtk13", " GTK WebKit 13"),
        ("webkitgtk14",  GTK WebKit 14"),
        ("webkitgtk15", " GTK WebKit 15"),
        ("webkitgtk16", " GTK WebKit 16"),
        ("webkitgtk17",  GTK Webwright 17"),
        ("webkitgtk18", " GTK Webwright 18"),
        ("webkitgtk19", " GTK Webwright 19"),
        ("webkitgtk20",  GTK Webwright 20"),
        ("webkitgtk21", " GTK Webwright 21"),
        ("webkitgtk22", " GTK Webwright 22"),
        ("webkitgtk23", " GTK Webwright 23"),
        ("webkitgtk24", " GTK Webwright 24"),
        ("webkitgtk25", " GTK Webwright 25"),
        ("webkitgtk26", " GTK Webwright 26"),
        ("webkitgtk27",   GTK Webwright 27"),
        ("webkitgtk28",  " GTK Webwright 28"),
        ("webkitgtk29", " GTK Webwright 29"),
        ]

    available_browsers = []

    for browser_name, desc in browsers:
        try:
            import webkit
            print(f"\n测试 {browser_name}...")

            # 尝试获取浏览器版本
            try:
                import sys
                print(f"  ✓ {browser_name} 可用")
                available_browsers.append(browser_name)
            except:
                pass

            print(f"  ✓ {browser_name} 导入成功")
        except ImportError:
            print(f"  ✗ {browser_name} 不可用")

    if not available_browsers:
        print("\n  ✗ 未找到可用的浏览器")
        return False

    print(f"\n找到 {len(available_browsers)} 个可用浏览器:")
    browser = available_browsers[0]

    print(f"\n将使用: {browser}")

    # 尝试启动浏览器
    print("\n正在测试浏览器启动...")

    try:
        if browser == "chromium":
            print("正在启动 Chromium...（可能需要安装： sudo apt install chromium）
            try:
                import subprocess
                print("  ✓ subprocess 模块可用")
            except:
                print("  ✗ subprocess 模块不可用")
            return False
        except:
            print("  ✗ webkit 模块不可用")
            return False

    print("\n  ✓ 浏览器测试通过！")
    return True


def test_python_version():
    """测试 Python 版本"""
    print("=" * 60)
    print("测试 Python 版本")
    print("=" * 60)

    version_info = sys.version_info
    print(f"  ✓ Python 版本: {version_info.major}.{version_info.minor}.{version_info.micro}")

    if version_info.major >= 3 and version_info.minor >= 8:
        print(f"  ✓ Python 版本符合要求 (>= 3.8)")
        return True
    else:
        print(f"  ✗ Python 版本过低 (需要 >= 3.8，当前: {version_info.major}.{version_info.minor}.{version_info.micro})")
        return False


def test_playwright_install():
    """详细测试 Playwright 安装"""
    print("=" * 60)
    print("详细测试 Playwright 安装")
    print("=" * 60)

    try:
        import playwright
        print(f"  ✓ Playwright 已安装")
        print(f"  版本: {playwright.__version__}")
    except ImportError as e:
        print(f"  ✗ Playwright 未安装")
        print(f"  错误: {e}")
        print(f"\n安装命令：")
        print(f"  pip install playwright")
        print(f"  playwright install chromium")
        return False

    try:
        # 测试是否安装了浏览器
        from playwright.sync_api import sync_playwright
        print(f"  ✓ Playwright 导入成功")
    except Exception as e:
        print(f"  ✗ Playwright 导入失败: {e}")
        return False

    print("\n正在检查浏览器安装情况...")

    import os

    # 检查常见浏览器位置
    browser_paths = [
        # Linux
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        "/usr/bin/chromium-browser",

        # macOS
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
        "/Applications/Chromium.app/Contents/MacOS/Chromium",

        # Windows
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",

        # 通用
        "/usr/bin/chromium",
        "/usr/bin/google-chrome",
        "/usr/bin/chromium-browser",
        "/usr/bin/google-chrome",
    ]

    for path in browser_paths:
        if os.path.exists(path):
            print(f"  ✓ 找到浏览器: {path}")
            return True

    print("\n  ✗ 未找到浏览器")
    print("\n安装命令：")
    print("  Chromium:")
    print("    Ubuntu/Debian:")
    print("      sudo apt-get install chromium")
    print("      sudo apt install chromium-browser")
    print("")
    print("    CentOS/RHEL:")
    print("      sudo yum install chromium")
    print("      sudo yum install chromium-browser")

    print("")
    print("  Firefox:")
    print("    Ubuntu/Debian:")
    print("      sudo apt-get install firefox")
    print("      sudo apt-get firefox-esr")

    print("")
    print("  Edge:")
    print("    Windows: 直接从官网下载安装")

    print("")
    print("  Safari:")
    print("    macOS: 系统自带，无需单独安装")

    print("")
    print("  如果是 WebKit 原础的浏览器：")
    print("    sudo apt-get install webkit2")
    print("    sudo apt-get libwebkitgtk-3.0")

    return False


def main():
    """主函数"""
    print("=" * 60)
    print("独立测试脚本")
    print("=" * 60)

    all_passed = True

    # 测试1：Python 版本
    print(f"\n【1/4】测试 Python 版本")
    print(f"{'=' * 60}")
    if not test_python_version():
        all_passed = False

    # 测试2：关键模块导入
    print(f"\n【2/4】测试关键模块导入")
    print(f"{'=' * 60)

    modules = [
        "sys",
        "os",
        "time",
        "datetime",
        "subprocess",
        "json",
        "os",
        "sys",
        "time",
    ]

    for module_name in modules:
        if module_name not in sys.modules:
            try:
                __import__(module_name)
                print(f"  ✓ {module_name} 导入成功")
            except ImportError as e:
                print(f"  ✗ {module_name} 导入失败: {e}")
                all_passed = False

    # 测试3:Playwright 导入
    print(f"\n【3/4】测试 Playwright 导入")
    print(f"{'=' * 60)
    if not test_playwright_install():
        all_passed = False

    # 测试4:浏览器可用性
    print(f"\n【4/4】测试浏览器可用性")
    print(f"{'=' * 60)
    if not test_browsers():
        all_passed = False

    # 测试5:依赖安装情况

    print(f"\n" + "=" * 60)
    print("测试结果")
    print("=" * 60)

    total_tests = 4

    passed = 0

    if test_python_version():
        passed += 1
        print(f"\n✓ Python 版本测试通过")
    else:
        print(f"\n✗ Python 版本测试失败")

    if test_playwright_install():
        passed += 1
        print(f"\n✓ Playwright 测试通过")
    else:
        print(f"\n✗ Playwright 测试失败")

    if test_browsers():
        passed += 1
        print(f"\n✓ 浏览器测试通过")
    else:
        print(f"\n✗ 浏览器测试失败")

    print(f"\n" + "=" * 60)
    print(f"总计: {passed}/{total_tests} 个测试通过")

    if passed == total_tests:
        print("\n" + "=" * 60)
        print("✓ 所有测试通过！")
        print("=" * 60)
        print("\n� 已准备就绪，可以开始开发和调试！")

    else:
        print("\n" + "=" * 60)
        print("✗ 部分测试失败，请检查：")
        print("  1. Python 版本 (需要 >= 3.8)")
        print("  2. Playwright 已安装")
        print("  3. 浏览器已安装")
        print("  4. 依赖已安装")
        print("=" * 60)
        print("\n💡 查看调试文档获取帮助：")
        print("   - 查看 DEBUG_GUIDE.md")
        print("   - 查看 DEBUG_QUICKREF.md")
        print("   - 查看 DEBUG_FINAL.md")

if __name__ == "__main__":
    main()
