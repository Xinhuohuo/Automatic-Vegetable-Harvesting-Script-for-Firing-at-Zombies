"""
最终测试脚本 - 只测试代码结构，不运行浏览器
"""
import os
import sys


def test_project_structure():
    """测试项目结构"""
    print("=" * 60)
    print("测试项目结构")
    print("=" * 60)

    # 检查必需的文件
    required_files = [
        "main.py",
        "config.py",
        "logger.py",
        "selectors.py",
        "battle_page.py",
        "base_page.py",
        "legion_page.py",
        "login_handler.py",
        "requirements.txt",
    ]

    print("\n检查必需文件:")
    all_exist = True
    for file in required_files:
        if os.path.exists(file):
            print(f"  ✓ {file}")
        else:
            print(f"  ✗ {file}")
            all_exist = False

    if all_exist:
        print("\n✓ 所有必需文件都存在")
    else:
        print("\n✗ 部分文件缺失")

    return all_exist


def test_python_syntax():
    """测试 Python 语法"""
    print("\n" + "=" * 60)
    print("测试 Python 语法")
    print("=" * 60)

    files_to_check = [
        "main.py",
        "config.py",
        "logger.py",
        "selectors.py",
        "battle_page.py",
        "base_page.py",
        "legion_page.py",
        "login_handler.py",
    ]

    syntax_ok = True
    for file in files_to_check:
        try:
            with open(file, 'r', encoding='utf-8') as f:
                code = f.read()
                compile(code, file, 'exec')
                print(f"  ✓ {file} - 语法正确")
        except SyntaxError as e:
            print(f"  ✗ {file} - 语法错误: {e}")
            syntax_ok = False

    if syntax_ok:
        print("\n✓ 所有文件语法正确")
    else:
        print("\n✗ 部分文件存在语法错误")

    return syntax_ok


def test_dependencies():
    """测试依赖"""
    print("\n" + "=" * 60)
    print("测试依赖")
    print("=" * 60)

    # 检查 Python 版本
    version = sys.version_info
    print(f"\nPython 版本: {version.major}.{version.minor}.{version.micro}")

    if version.major >= 3 and version.minor >= 8:
        print("  ✓ Python 版本符合要求 (>= 3.8)")
    else:
        print("  ✗ Python 版本不符合要求 (需要 >= 3.8)")
        return False

    # 检查依赖包
    packages = [
        "playwright",
    ]

    packages_ok = True
    for package in packages:
        try:
            __import__(package)
            print(f"  ✓ {package} - 已安装")
        except ImportError:
            print(f"  ✗ {package} - 未安装")
            packages_ok = False

    if packages_ok:
        print("\n✓ 所有依赖已安装")
    else:
        print("\n✗ 部分依赖缺失")

    return packages_ok


def test_imports_without_browser():
    """测试导入（不启动浏览器）"""
    print("\n" + "=" * 60)
    print("测试导入（不启动浏览器）")
    print("=" * 60)

    # 只测试不依赖 Playwright 的模块
    simple_modules = [
        ("config", "config"),
        ("logger", "logger"),
        ("selectors", "selectors"),
    ]

    all_ok = True
    for name, module_name in simple_modules:
        try:
            module = __import__(module_name)
            print(f"  ✓ {name} - 导入成功")
        except Exception as e:
            print(f"  ✗ {name} - 导入失败: {e}")
            all_ok = False

    if all_ok:
        print("\n✓ 基础模块导入成功")
    else:
        print("\n✗ 基础模块导入失败")

    return all_ok


def test_selectors():
    """测试定位器配置"""
    print("\n" + "=" * 60)
    print("测试定位器配置")
    print("=" * 60)

    try:
        import selectors

        # 检查每个定位器字典
        selector_dicts = {
            "LOGIN_SELECTORS": selectors.LOGIN_SELECTORS,
            "BATTLE_SELECTORS": selectors.BATTLE_SELECTORS,
            "BASE_SELECTORS": selectors.BASE_SELECTORS,
            "EXPERIENCE_HALL_SELECTORS": selectors.EXPERIENCE_HALL_SELECTORS,
            "LEGION_SELECTORS": selectors.LEGION_SELECTORS,
            "COMMON_SELECTORS": selectors.COMMON_SELECTORS,
        }

        all_ok = True
        for name, selector_dict in selector_dicts.items():
            if isinstance(selector_dict, dict):
                print(f"  ✓ {name} - {len(selector_dict)} 个配置")
            else:
                print(f"  ✗ {name} - 不是字典类型")
                all_ok = False

        if all_ok:
            print("\n✓ 所有定位器配置正确")
        else:
            print("\n✗ 部分定位器配置错误")

        return all_ok

    except Exception as e:
        print(f"  ✗ 导入 selectors 失败: {e}")
        return False


def show_summary(results):
    """显示测试摘要"""
    print("\n" + "=" * 60)
    print("测试结果摘要")
    print("=" * 60)

    total = len(results)
    passed = sum(1 for r in results.values() if r)
    failed = total - passed

    for test_name, result in results.items():
        status = "✓ 通过" if result else "✗ 失败"
        print(f"{test_name}: {status}")

    print(f"\n总计: {total} 个测试 | 通过: {passed} 个 | 失败: {failed} 个")

    if passed == total:
        print("\n🎉 所有测试通过！项目已准备就绪！")
        print("\n下一步:")
        print("  1. 安装浏览器: playwright install chromium")
        print("  2. 运行脚本: python main.py")
        print("  3. 选择模块并执行")
    else:
        print("\n⚠️  部分测试失败，请检查错误信息")


def main():
    """主函数"""
    print("=" * 60)
    print("向僵尸开炮自动化脚本 - 代码检查")
    print("=" * 60)

    results = {}

    # 测试项目结构
    results['项目结构'] = test_project_structure()

    # 测试 Python 语法
    results['Python 语法'] = test_python_syntax()

    # 测试依赖
    results['依赖检查'] = test_dependencies()

    # 测试导入
    results['模块导入'] = test_imports_without_browser()

    # 测试定位器
    results['定位器配置'] = test_selectors()

    # 显示摘要
    show_summary(results)


if __name__ == "__main__":
    main()
