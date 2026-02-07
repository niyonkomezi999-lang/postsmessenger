from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login
from .models import MessagePublie, Follow
from django.contrib.auth.decorators import login_required




def accueil(request):
    return render(request, 'posts/accueil.html')

def inscription(request):
    if request.method == "POST":
        nom = request.POST.get('username')
        email = request.POST.get('email')
        mdp = request.POST.get('password')
        prenom = request.POST.get('lastname')
        nom_famille = request.POST.get('nomfamille')

        if User.objects.filter(username=nom).exists():
            messages.error(request, "Ce nom d'utilisateur est déjà pris. Créer l'autre")
            return render(request, 'posts/inscription.html')

        nouvel_utilisateur = User.objects.create_user(
            username=nom,   
            email=email, 
            password=mdp,
            first_name=prenom,      
            last_name=nom_famille   
        )

        nouvel_utilisateur.save()
        
        return redirect('se_connecter') 

    return render(request, 'posts/inscription.html')

def se_connecter(request):
    if request.method == "POST":
        pseudo = request.POST.get('username')
        email_saisi = request.POST.get('email')
        mdp = request.POST.get('password')

        try:
            utilisateur = User.objects.get(username=pseudo)
            if utilisateur.email != email_saisi:
                messages.error(request, "L'email ne correspond pas à ce nom d'utilisateur.")
                return render(request, 'posts/se_connecter.html')
        except User.DoesNotExist:
            messages.error(request, "Cet utilisateur n'existe pas.")
            return render(request, 'posts/se_connecter.html')

        user = authenticate(request, username=pseudo, password=mdp)

        if user is not None:
            login(request, user)
            return redirect('creer_posts')
        else:
            messages.error(request, "Mot de passe incorrect.")
            
    return render(request, 'posts/se_connecter.html')

from django.shortcuts import render, redirect


@login_required 
def creer_posts(request):
    if request.method == "POST":
        texte = request.POST.get('contenu')
        if texte:

            MessagePublie.objects.create(
                contenu=texte,
                poster=request.user
            )
            return redirect('creer_posts')

    tous_ses_messages = MessagePublie.objects.filter(poster=request.user)
    return render(request, 'posts/creer_posts.html', {'messages': tous_ses_messages})

@login_required
def liste_utilisateurs(request):
    utilisateurs = User.objects.exclude(id=request.user.id)
    abonnements = Follow.objects.filter(abonne=request.user.id).values_list('gagnant_id',flat=True)

    return render(request, "posts/liste_utilisateurs.html", {'utilisateurs': utilisateurs, 'abonnements': abonnements})

@login_required
def desabone_abone(request, user_id):
    utilisateurs_cible = get_object_or_404(User, id=user_id)
    follow, created = Follow.objects.get_or_create(abonne=request.user, gagnant=utilisateurs_cible)
    if not created:
        follow.delete()
    
    return redirect("liste_utilisateurs")

@login_required
def voir_publication(request, user_id):
    utilisateur = get_object_or_404(User, id=user_id)

    if utilisateur == request.user :
        return redirect('liste_utilisateurs')
    
    est_abonne = Follow.objects.filter(
        abonne=request.user,
        gagnant=utilisateur
    ).exists()

    if not est_abonne :
        return redirect("liste_utilisateurs")
    
    publications = MessagePublie.objects.filter(
        poster_id= utilisateur
    ).order_by("-date_creation")

    return render(request, "posts/publications.html", {"utilisateur": utilisateur, "publications": publications})

@login_required
def tous_publications(request):
    utilisateurs_suivie = Follow.objects.filter(abonne=request.user.id).values_list('gagnant_id',flat=True)
    publications = MessagePublie.objects.filter(
        poster__id__in= utilisateurs_suivie
    ).order_by("-date_creation")
    return render(request, "posts/tous_publications.html", {"publications": publications})