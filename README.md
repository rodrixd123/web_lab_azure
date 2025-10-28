## 🧠 Objetivo del Proyecto

> Diseñar y desarrollar una aplicación web con el patrón de diseño MVC para usar el API de **Custom Vision AI** y mostrar las características de **precisión y recall** de una imagen seleccionada.

---

## 🚀 Tecnologías Utilizadas

| Componente | Descripción |
|-------------|-------------|
| **Python 3.x** | Lenguaje principal de desarrollo |
| **Flask** | Framework web ligero para el patrón MVC |
| **HTML5 / CSS3** | Interfaz visual y estilos (tema Galaxia ✨) |
| **Azure Custom Vision** | Servicio de IA para clasificación de imágenes |
| **Thunder Client / Postman** | Pruebas de consumo del endpoint de Azure |

---

## 🧩 Arquitectura del Proyecto (MVC)

```
vision_app/
│
├── app.py                  # Controlador (Controller)
│
├── models/
│   └── custom_vision.py    # Modelo (Model) → Lógica de conexión con Azure Custom Vision
│
├── templates/
│   └── index.html          # Vista (View) → Interfaz del usuario
│
└── static/
    └── styles.css          # Estilos visuales del sitio
```

### 🧠 Modelo (Model)
Encapsula la lógica de conexión con el **servicio Azure Custom Vision**.  
Envía la imagen al endpoint de predicción, recibe la respuesta JSON y devuelve la etiqueta más probable junto con su probabilidad.

### 🎮 Controlador (Controller)
Gestiona las rutas de Flask y las solicitudes del usuario.  
Recibe la imagen, llama al modelo, procesa los resultados y los envía a la vista.

### 🎨 Vista (View)
Interfaz web (HTML + CSS) donde el usuario puede subir una imagen, visualizarla en pantalla y ver el resultado de la predicción en la misma página.

---

## 🧰 Configuración e Instalación

### 1️⃣ Clonar el repositorio
```bash
git clone https://github.com/tu_usuario/vision-app.git
cd vision-app
```

### 2️⃣ Crear un entorno virtual (opcional)
```bash
python -m venv venv
venv\Scripts\activate   # En Windows
source venv/bin/activate  # En Linux/Mac
```

### 3️⃣ Instalar dependencias
```bash
pip install flask requests
```

### 4️⃣ Ejecutar la aplicación
```bash
python app.py
```

Luego abre tu navegador en:
👉 [http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## ☁️ Configuración de Azure Custom Vision

1. Entra a [https://portal.azure.com](https://portal.azure.com)  
   y crea un recurso **Custom Vision** con dos componentes:
   - *Training resource*
   - *Prediction resource*

2. Entra a [https://www.customvision.ai](https://www.customvision.ai)  
   y crea un nuevo proyecto de **Clasificación** (Multiclass).

3. Sube tus imágenes por categorías (por ejemplo, *Focos* y *Alicates*).  
   Asegúrate de tener **mínimo 2 etiquetas y 5 imágenes por etiqueta**.

4. Entrena el modelo y publícalo.  
   Copia los siguientes datos desde “Prediction URL”:
   - **Endpoint URL**
   - **Prediction Key**

5. Pega esos datos en el archivo `models/custom_vision.py`.

---

## 🧪 Pruebas con Thunder Client / Postman

Para verificar el endpoint manualmente:

- **Método:** `POST`  
- **URL:**  
  ```
  https://weblab-prediction.cognitiveservices.azure.com/customvision/v3.0/Prediction/<project_id>/classify/iterations/Iteration1/image
  ```
- **Headers:**
  ```
  Prediction-Key: TU_CLAVE
  Content-Type: application/octet-stream
  ```
- **Body:**  
  Selecciona “binary” y carga una imagen (`.jpg` o `.png`).

**Respuesta esperada:**
```json
{
  "predictions": [
    { "tagName": "Alicate", "probability": 0.9876 },
    { "tagName": "Foco", "probability": 0.0123 }
  ]
}
```

---

## 💫 Interfaz de Usuario (Vista)

La vista está diseñada con un **tema galáctico** 🌌:
- Fondo animado con estrellas.
- Botones neón con efectos de brillo.
- Vista previa instantánea de la imagen cargada.
- Resultados mostrados en una tarjeta translúcida.

🖼️ **Flujo:**
1. El usuario selecciona una imagen.  
2. Se muestra una vista previa.  
3. Al presionar **“Predecir”**, aparece la etiqueta y probabilidad del modelo.

---

## 📊 Métricas de Precisión y Recall

- **Precisión (Precision):** mide cuántas predicciones positivas fueron correctas.  
- **Recall (Sensibilidad):** mide cuántos verdaderos positivos fueron identificados correctamente.  

Estas métricas se pueden consultar dentro del portal de **Azure Custom Vision**, en la pestaña **“Performance”** del modelo publicado.

---

## 🧑‍💻 Autores

- **Nombre:** *Tu nombre completo*  
- **Carrera:** Ingeniería de Software con IA  
- **Fecha:** Octubre 2025  
- **Docente:** *Remigio Huarcaya Almeyda*

---

## 📚 Referencias

- [Documentación oficial de Azure Custom Vision](https://learn.microsoft.com/es-es/azure/cognitive-services/custom-vision-service/)
- [Microsoft Learn: Clasificar imágenes con Custom Vision](https://learn.microsoft.com/es-es/training/modules/classify-images-custom-vision/)
- [Flask Documentation](https://flask.palletsprojects.com/)

---

> 🪐 *“El futuro de la inteligencia artificial no es solo predecir imágenes, sino entenderlas.”*  
> — Proyecto de IA con Flask y Azure, 2025
