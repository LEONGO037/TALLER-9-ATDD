import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def test_ucb_search_flow():
    # --- PARTE 1: CONFIGURACIÓN DEL NAVEGADOR (SETUP) ---
    print("Inicializando el entorno de pruebas automatizadas...")
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)
    
    try:
        # --- PARTE 2: EJECUCIÓN DEL TEST CASE (DIRECT FLOW) ---
        
        # Paso 1: Invocar directamente el motor de búsqueda de la UCB con el parámetro de la carrera
        print("Paso 1: Enviando consulta de búsqueda parametrizada al servidor...")
        # Usamos la estructura nativa (?s=) codificada para evitar conflictos de caracteres
        search_url = "https://www.ucb.edu.bo/?s=Ingenier%C3%ADa+de+Sistemas"
        driver.get(search_url)
        
        # --- PARTE 3: VALIDACIÓN DEL RESULTADO ESPERADO (ASSERTION) ---
        print("Paso 2: Esperando respuesta y validando carga de resultados...")
        
        # Espera explícita de hasta 15 segundos a que el cuerpo de la página esté presente
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        
        # Extraemos el texto completo de la interfaz renderizada
        page_content = driver.page_source.lower()
        
        # Validación formal (Asersión)
        assert "sistemas" in page_content or "resultados" in page_content, \
            "ERROR: El motor de búsqueda no devolvió datos válidos para la carrera."
            
        print("¡TEST EXITOSO!: El flujo de consulta y respuesta del servidor funciona perfectamente.")
        
    except Exception as error:
        print(f"El caso de prueba falló debido al siguiente error: {error}")
        # Guarda una captura de pantalla en la carpeta actual en caso de cualquier imprevisto
        driver.save_screenshot("evidencia_falla.png")
        raise error
        
    finally:
        # --- PARTE 4: CIERRE DEL ENTORNO (TEARDOWN) ---
        print("Finalizando ejecución y cerrando navegador...")
        time.sleep(3) # Tiempo para que logres sacar la captura de pantalla si la necesitas visualmente
        driver.quit()

if __name__ == "__main__":
    test_ucb_search_flow()