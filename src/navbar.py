import json
from browser import ajax, html

def create():
    navbar = html.DIV(Id="navbar", Class="navbar")

    brand = html.A(href="#hero", Class="nav-brand")
    brand <= html.IMG(src="img/pythonmozambique-logo.png", alt="Python Moçambique", Class="nav-logo")
    navbar <= brand

    toggle = html.BUTTON(Class="nav-toggle", type="button")
    toggle.attrs["aria-label"] = "Abrir menu"
    toggle.attrs["aria-expanded"] = "false"
    toggle.attrs["aria-controls"] = "nav-links"
    for _ in range(3):
        toggle <= html.SPAN()
    navbar <= toggle

    links_box = html.DIV(Id="nav-links", Class="nav-links")

    def fill_links(req):
        if req.status != 200:
            return
        for item in json.loads(req.text):
            kwargs = {"href": item["href"], "Class": "nav-link"}
            if item.get("external"):
                kwargs["target"] = "_blank"
                kwargs["rel"] = "noopener noreferrer"
            links_box <= html.A(item["label"], **kwargs)

    ajax.get("data/nav.json", oncomplete=fill_links)

    navbar <= links_box
    return navbar


def bind(document):
    pass