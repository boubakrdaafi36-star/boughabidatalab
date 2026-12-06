from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import ContactForm

# ---------------------------------------------------------------------------
# Contenu éditable : services et tarifs.
# Modifiez les listes ci-dessous pour mettre à jour le site.
# ---------------------------------------------------------------------------

SERVICES = [
    {
        "slug": "rapport",
        "name": "Rapport sur demande",
        "problem": "Vous avez besoin d'un rapport Excel ou PDF clair, mais pas le temps de le préparer.",
        "delivery": "Un rapport que je prépare moi-même à partir de vos données, avec graphiques, "
        "commentaires et mise en page à vos couleurs.",
        "price": "2 500 – 6 000 DH",
        "delay": "1 à 2 semaines",
    },
    {
        "slug": "business-analysis",
        "name": "Business analysis",
        "problem": "Vos chiffres existent, mais vous ne savez pas clairement où vous gagnez, "
        "où vous perdez et quoi changer.",
        "delivery": "Une analyse de votre activité (ventes, coûts, rentabilité, tendances) avec des constats "
        "chiffrés et des pistes d'amélioration concrètes, présentée lors d'un échange.",
        "price": "à partir de 3 000 DH",
        "delay": "1 à 3 semaines",
    },
]

PROCESS = [
    ("Appel de diagnostic", "30 minutes, gratuit. Vous présentez votre besoin, j'évalue vos données et le livrable adapté."),
    ("Devis fixe", "Un prix et un délai fermes, par écrit, avant tout travail."),
    ("Livraison", "Le rapport ou l'analyse préparé sur vos données, présenté lors d'un court échange."),
    ("Suivi", "Deux semaines pour vos questions et corrections, puis de nouveaux rapports à la demande."),
]

PRINCIPLES = [
    "Je prépare des rapports et des analyses : vous gardez la décision. Aucun conseil d'achat ou de vente de titres.",
    "Vos fichiers restent confidentiels et sont supprimés de mes machines à la fin du projet.",
    "Paiement : 50 % à la commande, 50 % à la livraison. Virement bancaire au Maroc, PayPal pour l'étranger.",
]


def home(request):
    return render(
        request,
        "core/home.html",
        {
            "services": SERVICES,
            "process": PROCESS,
            "nav": "home",
        },
    )


def services(request):
    return render(
        request,
        "core/services.html",
        {
            "services": SERVICES,
            "process": PROCESS,
            "principles": PRINCIPLES,
            "nav": "services",
        },
    )


def about(request):
    return render(request, "core/about.html", {"principles": PRINCIPLES, "nav": "about"})


def contact(request):
    initial = {}
    if request.GET.get("sujet") in dict(ContactForm.Meta.model.SUBJECTS):
        initial["subject"] = request.GET["sujet"]

    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Demande envoyée. Je vous réponds sous 24 heures ouvrées pour fixer l'appel de diagnostic.",
            )
            return redirect("contact")
    else:
        form = ContactForm(initial=initial)
    return render(request, "core/contact.html", {"form": form, "nav": "contact"})
