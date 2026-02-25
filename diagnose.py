"""
诊断脚本 - 检查代码问题
"""
import sys
import traceback


def check_import_issue():
    """检查导入问题"""
    print("=" * 60)
    print("检查导入问题")
    print("=" * 60)

    # 测试1：直接导入 selectors
    print("\n测试1: 直接导入 selectors 模块")
    try:
        import selectors
        print("✓ selectors 模块导入成功")
        print(f"  模块文件: {selectors.__file__}")
        print(f"  模块内容: {dir(selectors)}")
    except Exception as e:
        print(f"✗ selectors 模块导入失败: {e}")
        traceback.print_exc()

    # 测试2：导入常量
    print("\n测试2: 导入 LOGIN_SELECTORS")
    try:
        from selectors import LOGIN_SELECTORS
        print(f"✓ LOGIN_SELECTORS 导入成功")
        print(f"  内容: {LOGIN_SELECTORS}")
    except Exception as e:
        print(f"✗ LOGIN_SELECTORS 导入失败: {e}")
        traceback.print_exc()

    # 测试3：检查是否有 SelectSelector
    print("\n测试3: 检查 SelectSelector 是否存在")
    try:
        from playwright.sync_api import Page
        print("✓ Page 类型存在")
    except ImportError as e:
        print(f"✗ Page 类型不存在: {e}")
    except Exception as e:
        print(f"✗ 其他错误: {e}")
        traceback.print_exc()

    # 测试4：列出 selectors 模块的所有属性
    print("\n测试4: 列出 selectors 模块的所有属性")
    try:
        import selectors
        attrs = [attr for attr in dir(selectors) if not attr.startswith('_')]
        print(f"  找到 {len(attrs)} 个属性:")
        for attr in attrs:
            print(f"    - {attr}")
    except Exception as e:
        print(f"✗ 列出属性失败: {e}")


def check_playwright_issue():
    """检查 Playwright 问题"""
    print("\n" + "=" * 60)
    print("检查 Playwright 问题")
    print("=" * 60)

    # 测试1：检查是否安装
    print("\n测试1: 检查 Playwright 是否安装")
    try:
        import playwright
        print(f"✓ Playwright 已安装")
        print(f"  Playwright 已安装")
        print(f"  路径: {playwright.__file__}")
    except ImportError as e:
        print(f"✗ Playwright 未安装: {e}")
    except Exception as e:
        print(f"✗ 其他错误: {e}")

    # 测试2：检查 sync_api
    print("\n测试2: 检查 playwright.sync_api")
    try:
        from playwright.sync_api import sync_playwright
        print("✓ playwright.sync_api 导入成功")
    except ImportError as e:
        print(f"✗ playwright.sync_api 导入失败: {e}")
    except Exception as e:
        print(f"✗ 其他错误: {e}")

    # 测试3：检查 Page
    print("\n测试3: 检查 Page 类型")
    try:
        from playwright.sync_api import Page
        print(f"✓ Page 类型导入成功")
        print(f"  类型: {type(Page)}")
    except ImportError as e:
        print(f"✗ Page 类型导入失败: {e}")
    except Exception as e:
        print(f"✗ 其他错误: {e}")


def main():
    """主函数"""
    check_import_issue()
    check_playwright_issue()

    print("\n" + "=" * 60)
    print("诊断完成")
    print("=" * 60)


if __name__ == "__main__":
    main()
