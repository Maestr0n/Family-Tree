from fastapi.responses import HTMLResponse
from fastapi import FastAPI
from pydantic import BaseModel

class Relative(BaseModel):
    """
    Pydantic-модель, описывающая одного родственника в семейном древе.
    FastAPI использует её для автоматической проверки входящих JSON-данных.
    """
    name: str            # Имя родственника (например, "Иван")
    role: str            # Роль / Кем приходится (например, "отец")
    related_to: str | None = None  # К кому привязана роль. None означает корень дерева (например, "Я").
    
# Инициализация основного приложения FastAPI
app = FastAPI()

@app.post("/generate-tree")
def build_tree(relatives: list[Relative]):
    """
    Эндпоинт генерации графа (Mermaid).
    Принимает на вход список объектов Relative (json массив) с фронтенда.
    Возвращает строку-скрипт для отрисовки дерева в браузере.
    """
    # "graph TD" - это команда для Mermaid.js создать директивный граф (Top-Down / Сверху-Вниз)
    mermaid_code = "graph TD\n"
    
    # Перебираем всех полученных родственников
    for rel in relatives:
        # Если родственник к кому-то относится (то есть он не корень древа)
        if rel.related_to:
            # Рисуем стрелочку в формате Mermaid: [Имя] -->|роль| [К кому относится]
            mermaid_code += f"    {rel.name} -->|{rel.role}| {rel.related_to}\n"
            
    # Отдаем сформированный код обратно на клиент
    return {"mermaid_code": mermaid_code}

@app.get("/")
def home():
    """
    Главная страница сайта (Frontend).
    Срабатывает при переходе по корневому адресу (http://127.0.0.1:8000/).
    Считывает HTML-файл и отдает его как веб-страницу (а не просто как текст).
    """
    with open("index.html", "r", encoding="utf-8") as file:
        return HTMLResponse(content=file.read())
