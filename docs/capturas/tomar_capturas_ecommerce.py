from playwright.sync_api import sync_playwright

OUTPUT_DIR = "/home/andrei/repositorios/plataforma_ecommerce/docs/capturas"

def capturar_ecommerce():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            device_scale_factor=2
        )
        page = context.new_page()

        print("[1/3] Capturando Home / Portada de la tienda...")
        page.goto("http://localhost:3000", wait_until="networkidle", timeout=15000)
        page.wait_for_timeout(2000)
        page.screenshot(path=f"{OUTPUT_DIR}/01_ecommerce_home.png")

        print("[2/3] Capturando Catálogo de Productos...")
        page.goto("http://localhost:3000/products", wait_until="networkidle", timeout=15000)
        page.wait_for_timeout(2000)
        page.screenshot(path=f"{OUTPUT_DIR}/02_ecommerce_productos.png")

        print("[3/3] Capturando Dashboard Administrativo...")
        page.goto("http://localhost:3000/dashboardadmin", wait_until="networkidle", timeout=15000)
        page.wait_for_timeout(2000)
        page.screenshot(path=f"{OUTPUT_DIR}/03_ecommerce_dashboard_admin.png")

        browser.close()
        print("Capturas de Plataforma E-Commerce completadas!")

if __name__ == "__main__":
    capturar_ecommerce()
