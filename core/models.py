from django.db import models


class ContactRequest(models.Model):
    SUBJECTS = [
        ("rapport", "Rapport sur demande"),
        ("analyse", "Business analysis"),
        ("autre", "Autre demande"),
    ]

    name = models.CharField("Nom", max_length=120)
    company = models.CharField("Entreprise", max_length=160, blank=True)
    email = models.EmailField("E-mail")
    phone = models.CharField("Téléphone", max_length=40, blank=True)
    subject = models.CharField("Sujet", max_length=20, choices=SUBJECTS)
    message = models.TextField("Message")
    created_at = models.DateTimeField("Reçu le", auto_now_add=True)
    handled = models.BooleanField("Traité", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "demande de contact"
        verbose_name_plural = "demandes de contact"

    def __str__(self):
        return f"{self.name} — {self.get_subject_display()}"
