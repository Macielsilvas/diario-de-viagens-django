from django import forms
from .models import Viagem


class ViagemForm(forms.ModelForm):

    class Meta:
        model = Viagem
        fields = '__all__'

    def clean_dias(self):
        dias = self.cleaned_data['dias']

        if dias < 1 or dias > 365:
            raise forms.ValidationError(
                "A viagem deve ter entre 1 e 365 dias."
            )

        return dias