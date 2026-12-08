# Asistența ChatGPT la tema Python E66

Această fișă rezumă discuția de lucru și deciziile tehnice care pot fi verificate în proiect.

| Întrebarea discutată | Decizia aplicată | Unde se verifică |
| --- | --- | --- |
| Cum se personalizează tema fără introducerea lui X și Y de la tastatură? | Programul numără caracterele din prenumele și numele studentului. Pentru E66 rezultă X = 11 și Y = 8. | [Datele studentului](E66/Buzatoiu.Yanis.Daniel/date_student.py) |
| Câți manageri și câte taskuri se creează când Y = 8? | Enunțul dă rapoartele Y/5 și Y/6, fără o regulă de rotunjire. Proiectul folosește împărțirea întreagă. Exemplul creează un manager cu un task. | [Rularea problemei 1](E66/Buzatoiu.Yanis.Daniel/problema1/main.py) |
| Cum se verifică afișarea specifică restului 5? | Testul creează un manager cu două taskuri diferite, capturează textul afișat și îl compară cu lista celor două stări. | [Testele pentru Manager](E66/Buzatoiu.Yanis.Daniel/tests/test_manager.py) |
| Cum se verifică interfața web? | Pagina citește CSV-ul și folosește aceeași funcție de trasare ca programul local. Testele controlează selecțiile, culorile, markerii și răspunsul paginii cu trei imagini. | [Interfața Flask](E66/Buzatoiu.Yanis.Daniel/problema2/interfata.py) și [testele graficelor](E66/Buzatoiu.Yanis.Daniel/tests/test_grafice.py) | https://chatgpt.com/share/6b1812ac-bd1c-83ea-8df3-22c89649bacc
