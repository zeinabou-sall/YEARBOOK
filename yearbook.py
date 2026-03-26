from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pandas as pd
import os

def page_de_garde():
    """Génère la page de garde"""
    
    page = Image.new("RGB", (3508, 2480), color="#3d2683")
    
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    logo_path = os.path.join(script_dir, "SUPINFO_LOGO_QUADRI.jpg")
    
    print(f"🔍 Recherche du logo à : {logo_path}")
    print(f"📁 Logo existe ? {os.path.exists(logo_path)}")
    
    if os.path.exists(logo_path):
        print(" Logo trouvé !")
        logo = Image.open(logo_path)
        
        
        if logo.mode != 'RGBA':
            logo = logo.convert('RGBA')
        
        
        logo = logo.resize((1000, 1000), Image.Resampling.LANCZOS)
        
       
        position = ((3508 - 1000) // 2, 600)
        page.paste(logo, position, logo if logo.mode == 'RGBA' else None)
        print("Logo collé sur la page !")
    else:
        print("Logo non trouvé !")
    
    
    phrase = ImageDraw.Draw(page)
    police = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size=120)
    
    texte = " SUPINFO paris - 2025-2026"
    bbox = phrase.textbbox((0, 0), texte, font=police)
    largeur_texte = bbox[2] - bbox[0]
    x_centre = (3508 - largeur_texte) // 2
    
    phrase.text((x_centre, 1800), texte, font=police, fill="white")
    
    print("Page de garde générée !")
    return page


def page_ensemble():
    """Génère la page de groupe"""
    
    page = Image.new("RGB", (3508, 2480), color="white")
    
    
    script_dir = os.path.dirname(os.path.abspath(__file__))
    image_path = os.path.join(script_dir, "photoClasse.png")
    
    print(f"🔍 Script situé dans : {script_dir}")
    print(f"🔍 Recherche de l'image à : {image_path}")
    print(f"📁 Fichier existe ? {os.path.exists(image_path)}")
    
    if os.path.exists(image_path):
        print("Photo trouvée !")
        image = Image.open(image_path)
        
        
        largeur_max = 3400  
        hauteur_max = 2000
        
        image.thumbnail((largeur_max, hauteur_max), Image.Resampling.LANCZOS)
        
        
        position = ((3508 - image.width) // 2, 380)
        page.paste(image, position)
    
    else:
        print("Photo non trouvée !")
    
    
    phrase = ImageDraw.Draw(page)
    police = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", size=120)  
    

    texte = "Ma Promotion Bachelor 1 2025-2026"
    bbox = phrase.textbbox((0, 0), texte, font=police)
    largeur_texte = bbox[2] - bbox[0]
    x_centre = (3508 - largeur_texte) // 2
    
    phrase.text((x_centre, 150), texte, font=police, fill="black")
    
    print("Page de groupe générée !")

    return page

def creer_page(orientation="portrait", color="white"):
    """Crée une page A4 en portrait ou paysage."""
    largeur_portrait, hauteur_portrait = 2480, 3508  
    
    if orientation.lower() == "paysage":
        largeur, hauteur = hauteur_portrait, largeur_portrait
    else:
        largeur, hauteur = largeur_portrait, hauteur_portrait
    
    page = Image.new("RGB", (largeur, hauteur), color=color)
    return page, (largeur, hauteur)


def page_eleve(show_quotes=True, photo_size=(450, 450), orientation="paysage"):
    """Génère la page des élèves avec badges, en portrait ou paysage."""
    
    
    page, (L, H) = creer_page(orientation, color="white")
    draw = ImageDraw.Draw(page)
    
   
    if orientation == "paysage":
        rows, cols = 3, 4  
    else:
        rows, cols = 4, 3  

   
    margin_x = 150
    margin_y = 100
    text_height = 250 
    
    
    total_width = L - 2 * margin_x
    total_height = H - 2 * margin_y
    spacing_x = (total_width - cols * photo_size[0]) // (cols - 1) if cols > 1 else 0
    spacing_y = (total_height - rows * (photo_size[1] + text_height)) // (rows - 1) if rows > 1 else 0
    
    
    try:
        font_name = ImageFont.truetype('SuperMagic-Regular.otf', 70)
        font_quote = ImageFont.truetype('VintageCharm-Regular.otf', 50)
        print("✓ Polices personnalisées chargées")
    except:
        try:
            font_name = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 70)
            font_quote = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 50)
            print("✓ Polices système chargées")
        except:
            font_name = ImageFont.load_default()
            font_quote = ImageFont.load_default()
    
    
    df = pd.read_excel('data/promotion.xlsx')
    students_data = []
    
    for _, row in df.iterrows():
        filename = f"{row['ID']}.jpeg"
        photo_path = os.path.join('data/images', filename)
        
        if not os.path.exists(photo_path):
            print(f"⚠️ Image manquante : {photo_path}")
            continue
        
        student = {
            'ID': row['ID'],
            'prenom': row['Prénom'],
            'nom': row['Nom'],
            'role': int(row['Délégué']),
            'blur': bool(row['Floutage']),
            'photo_path': photo_path,
            'quote': ''
        }
        
        citation_path = os.path.join('data/citations', filename.replace('.jpeg', '.txt'))
        if os.path.exists(citation_path):
            with open(citation_path, 'r', encoding='utf-8') as f:
                student['quote'] = f.read().strip()
        
        students_data.append(student)
    
    
    max_students = rows * cols
    
    for idx, student in enumerate(students_data[:max_students]):
        row_idx = idx // cols
        col_idx = idx % cols
        
        x = margin_x + col_idx * (photo_size[0] + spacing_x)
        y = margin_y + row_idx * (photo_size[1] + text_height + spacing_y)
        
        photo = Image.open(student['photo_path']).resize(photo_size, Image.Resampling.LANCZOS)
        
        if student['blur']:
            photo = photo.filter(ImageFilter.GaussianBlur(radius=10))
        
        
        page.paste(photo, (x, y))
        
      
        if student['role'] in [1, 2]:
            color = "#FFD700" if student['role'] == 1 else "#C0C0C0"
            badge_size = 70
            draw.rectangle(
                [x + photo_size[0] - badge_size - 8, y + 8, 
                 x + photo_size[0] - 8, y + badge_size + 8],
                fill=color, outline="black", width=3
            )
        
       
        nom_complet = f"{student['prenom']} {student['nom']}"
        draw.text(
            (x + photo_size[0]//2, y + photo_size[1] + 30),
            nom_complet,
            font=font_name,
            fill="#000000",
            anchor="mt"
        )
        
        
        if show_quotes and student['quote']:
            citation = f"« {student['quote']} »"
            max_width = photo_size[0] - 20
            words = citation.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + " " + word if current_line else word
                bbox = draw.textbbox((0, 0), test_line, font=font_quote)
                if bbox[2] - bbox[0] <= max_width:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            
            if current_line:
                lines.append(current_line)
            
            line_height = 55
            start_y = y + photo_size[1] + 120
            
            for i, line in enumerate(lines[:4]):
                draw.text(
                    (x + photo_size[0]//2, start_y + (i * line_height)),
                    line,
                    font=font_quote,
                    fill="#333333",
                    anchor="mt"
                )
                
    print(f"✅ Page élèves générée ({orientation}) avec {len(students_data[:max_students])} étudiants !")
    return page

def generer_pdf(output_filename="yearbook_2025.pdf"):
    """Génère le PDF complet avec pages en portrait et paysage."""
    print(" Génération des pages...")
    
    pages = [
        page_de_garde(),                            
        page_ensemble(),                             
        page_eleve(show_quotes=True, orientation="paysage"), 
        page_eleve(show_quotes=True, orientation="portrait"), 
    ]
    
    print("Sauvegarde du PDF...")
    pages[0].save(
        output_filename,
        save_all=True,
        append_images=pages[1:], 
        resolution=300.0,
        quality=95
    )
    
    print(f"✅ PDF généré avec succès : {output_filename}")
    
    try:
        os.startfile(output_filename)
    except:
        print("💡 Ouvre manuellement ton fichier :", output_filename)


if __name__ == "__main__":
    
    generer_pdf()
    
    
    print("\n Génération des pages individuelles...")
    
    page1 = page_de_garde()
    page1.save("page_de_garde.png")
    
    page2 = page_ensemble()
    page2.save("page_ensemble.png")
    
    page3 = page_eleve(show_quotes=True)
    page3.save("page_eleve.png")
    
    print("\n Toutes les pages ont été générées !")