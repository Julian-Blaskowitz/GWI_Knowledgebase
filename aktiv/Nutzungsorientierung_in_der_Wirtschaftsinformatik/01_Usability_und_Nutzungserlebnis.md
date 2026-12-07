---
marp: true
style: |
  section {
    background-color: #ffffff;
    color: #1a1a1a;
    font-family: 'Segoe UI', 'Calibri', 'Liberation Sans', sans-serif;
    padding: 50px 70px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
  }
  h1 {
    font-size: 34px;
    font-weight: 400;
    margin-top: 25px;
    margin-bottom: 50px;
  }
  ul {
    list-style: none;
    padding-left: 0;
    margin: 0;
  }
  /* Hauptpunkte (grünes Quadrat) */
  ul > li {
    position: relative;
    padding-left: 35px;
    font-size: 24px;
    line-height: 1.4;
    margin-bottom: 24px;
  }
  ul > li::before {
    content: '';
    position: absolute;
    left: 0;
    top: 12px;
    width: 9px;
    height: 9px;
    background-color: #7ab51d;
  }
  /* Unterpunkte (kleiner grüner Kreis) */
  ul ul {
    margin-top: 10px;
  }
  ul ul > li {
    padding-left: 25px;
    font-size: 22px;
    margin-bottom: 8px;
  }
  ul ul > li::before {
    content: '';
    position: absolute;
    left: 0;
    top: 11px;
    width: 7px;
    height: 7px;
    border-radius: 50%;
    background-color: #7ab51d;
  }
  /* Diagramm unten zentrieren */
  p:last-of-type {
    text-align: center;
    margin-top: auto;
    margin-bottom: 10px;
  }
  img {
    max-width: 85%;
    height: auto;
  }
---

# Nutzungsorientierung in der Wirtschaftsinformatik

* Ausrichtung an den **Bedürfnissen** der **digitalen Nutzer**, bestmögliche Zufriedenstellung der Nutzer von Informationssystemen:
  * ***Value in Context*** bei den Nutzern.
  * ***Value in Use*** auf der Seite der Kunden.
* Die **Gebrauchstauglichkeit** (Usability) und das **Nutzungserlebnis** (User Experience) sind für die erfolgreiche Nutzung von Informationssystemen erfolgskritisch!

![Usability und Nutzungserlebnis](../../assets/Nutzungsorientierung_in_der_Wirtschaftsinformatik/Usability_und_Nutzungserlebnis.png)
