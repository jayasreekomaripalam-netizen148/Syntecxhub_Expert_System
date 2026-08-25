cat > README.md <<'MD'
# Syntecxhub Expert System

## Artificial Intelligence Internship – Week 1

### Project 2: Expert System using Forward Chaining

This project implements a rule-based **Expert System** using a **forward-chaining rule engine**.

The system starts with a set of known facts and repeatedly applies rules whose conditions are satisfied. Each newly derived conclusion is added to the fact base and can trigger additional rules, enabling **multi-step reasoning**.

---

## Features

- Fact base / knowledge base
- Forward-chaining rule engine
- Rule-based inference
- Multi-step chaining
- Automatic fact derivation
- Full reasoning log
- Console-based output
- Duplicate conclusion prevention
- No external Python dependencies

---

## How It Works

The system begins with the following facts:

```text
fever
cough
