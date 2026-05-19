import flet as ft
from db import main_db

def main_page(page: ft.Page):
    page.title = "ToDo List"
    page.theme_mode = ft.ThemeMode.LIGHT

    task_list = ft.Column()

    def view_task(task_id, task_text):
        task_field = ft.TextField(value=task_text, expand=True, read_only=True)

        # СОХРАНЕНИЕ
        def save_edit(e):
            main_db.update_task(task_id, task_field.value)
            task_field.read_only = True
            page.update()

        save_button = ft.ElevatedButton("Сохранить", on_click=save_edit)

        # РЕДАКТИРОВАНИЕ
        def enable_edit(e):
            task_field.read_only = False
            page.update()

        edit_button = ft.ElevatedButton("Редактировать", on_click=enable_edit)

        # УДАЛЕНИЕ
        def remove_task(e):
            main_db.delete_task(task_id)
            task_list.controls.remove(task_row)
            page.update()

        delete_button = ft.ElevatedButton(
            "Удалить",
            on_click=remove_task,
            bgcolor=ft.Colors.RED,
            color=ft.Colors.WHITE
        )

        task_row = ft.Row([task_field, edit_button, save_button, delete_button])
        return task_row

    # ДОБАВЛЕНИЕ ЗАДАЧИ
    def add_task_flet(e):
        if task_input.value:
            task_text = task_input.value.strip()
            task_id = main_db.add_task(task_text)
            task_input.value = ""
            task_list.controls.append(view_task(task_id, task_text))
            page.update()

    task_input = ft.TextField(label="Введите задачу", on_submit=add_task_flet)
    page.add(task_input, task_list)

if __name__ == "__main__":
    main_db.init_db()
    ft.run(main=main_page)