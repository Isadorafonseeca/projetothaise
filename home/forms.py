from django import forms
from .models import Livro


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = [
            "titulo",
            "autor",
            "editora",
            "ano",
            "paginas",
            "categoria",
            "isbn",
            "idioma",
            "descricao",
            "cadastrado_por",
        ]


class ConsultaForm(forms.Form):
    nome = forms.CharField(max_length=200, required=True, label="Nome do livro")
