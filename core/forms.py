from django import forms

from .models import ContactRequest


class ContactForm(forms.ModelForm):
    # Champ piège invisible : les robots le remplissent, les humains non.
    website = forms.CharField(required=False, widget=forms.HiddenInput)

    class Meta:
        model = ContactRequest
        fields = ["name", "company", "email", "phone", "subject", "message"]
        widgets = {
            "name": forms.TextInput(attrs={"autocomplete": "name"}),
            "company": forms.TextInput(attrs={"autocomplete": "organization"}),
            "email": forms.EmailInput(attrs={"autocomplete": "email"}),
            "phone": forms.TextInput(attrs={"autocomplete": "tel", "inputmode": "tel"}),
            "message": forms.Textarea(
                attrs={
                    "rows": 6,
                    "placeholder": "Ex. : j'ai besoin d'un rapport mensuel sur les ventes de mes agences, "
                    "ou d'une analyse de la rentabilité de mes produits.",
                }
            ),
        }
        error_messages = {
            "name": {"required": "Indiquez votre nom."},
            "email": {
                "required": "Indiquez votre e-mail pour recevoir la réponse.",
                "invalid": "Cet e-mail n'est pas valide. Vérifiez le format nom@domaine.ma.",
            },
            "subject": {"required": "Choisissez le sujet de votre demande."},
            "message": {"required": "Décrivez votre besoin en quelques lignes."},
        }

    def clean_website(self):
        if self.cleaned_data.get("website"):
            raise forms.ValidationError("Envoi refusé.")
        return ""
