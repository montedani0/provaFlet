import flet as ft
i=0


def main(page: ft.Page):
    mytxt = ft.Text(value="Ciao oopoo",
                    size=40,
                    color= "red",)
    page.controls.append(mytxt)
    page.update()
    mytxt2 = ft.Text(value="sottotitolo",
                    size=24,
                    color="blue", )
    page.add(mytxt2) #fa insieme .append e .update


    row1 = ft.Row([ft.Text("colonna 1 "),
                   ft.Text("colonna 2 "),
                   ft.Text("colonna 3 ")], alignment=ft.MainAxisAlignment.CENTER)

    page.add(row1)


ft.app(target=main)