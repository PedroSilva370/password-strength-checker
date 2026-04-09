# Password Strength Analyzer

This project is a Python program that analyzes a user-provided password and classifies its strength based on predefined criteria.

**Note:** The code and user interaction messages are written in Portuguese.

---

## Overview

The program evaluates a password by checking:

- Length of the password  
- Presence of uppercase letters  
- Presence of lowercase letters  
- Presence of numeric digits  
- Presence of special characters  

Based on these factors, the password is classified into one of the following categories:

- Weak  
- Medium  
- Strong  

---

## Classification Criteria

- **Weak**
  - Password length is less than 6 characters  
  - Or does not meet minimum complexity requirements  

- **Medium**
  - Password length between 6 and 9 characters  
  - Contains lowercase letters and numbers  

- **Strong**
  - Password length of 10 or more characters  
  - Contains uppercase letters, lowercase letters, numbers, and special characters  

---

## How to Run

1. Ensure Python is installed on your system  
2. Run the script:

```bash
python nome_do_arquivo.py
```

3. Enter a password when prompted  

---

## Example

```
Envie sua senha para analise: Senha123!

Resultado:
{
 'tamanho': 9,
 'tem_maiuscula': True,
 'tem_minuscula': True,
 'tem_numero': True,
 'tem_especial': True,
 'forca': 'Media'
}
```

---

## Project Structure

```
project/
 ├── analyzer.py
 └── README.md
```

---

## Purpose

This project was developed for educational purposes, focusing on fundamental Python concepts such as:

- Conditional statements  
- Boolean logic  
- String processing  
- Basic program structure  

---

## Possible Improvements

- Improved classification logic  
- User feedback with suggestions for stronger passwords  
- Support for multiple password inputs  
- Integration with a graphical interface  

---

## Author

Pedro Gaudencio
