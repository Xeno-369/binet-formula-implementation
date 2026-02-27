# 🧬 Fibonacci : Binet Formula Implementation

[![Python Version](https://img.shields.io/badge/python-3.x-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Calculer les nombres de Fibonacci sans récursion ! 🚀 Ce projet utilise la **Formule de Binet** pour obtenir n'importe quel terme de la suite instantanément, avec une complexité temporelle constante.

## 🧐 À propos du projet

La plupart des implémentations de la suite de Fibonacci utilisent la récursion ou des boucles itératives. Bien que pédagogiques, elles deviennent lentes pour de grandes valeurs. Ce script utilise l'approche mathématique pure via le **Nombre d'Or ($\phi$)**.

### Pourquoi la Formule de Binet ?
Contrairement à la récursion classique ($O(2^n)$), la formule de Binet permet de calculer $F_n$ directement :

$$F_n = \frac{\phi^n - \psi^n}{\sqrt{5}}$$

Où :
* $\phi = \frac{1 + \sqrt{5}}{2}$
* $\psi = \frac{1 - \sqrt{5}}{2}$

## ✨ Caractéristiques

* **Vitesse** : Complexité en $O(1)$ (temps constant).
* **Robustesse** : Gestion complète des erreurs de saisie (entrées non numériques, nombres négatifs).
* **Précision** : Utilisation de `round()` pour compenser les limites de précision des nombres flottants.

## 🚀 Installation et Utilisation

1. **Cloner le dépôt** :
   ```bash
   git clone [https://github.com/Xeno-369/binet-formula-implementation.git](https://github.com/Xeno-369/binet-formula-implementation.git)
