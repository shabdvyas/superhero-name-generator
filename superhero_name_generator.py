#!/usr/bin/env python3
"""Superhero Name Generator - create original heroes with powers and origins."""
import argparse, random

PREFIXES = ["Captain", "Doctor", "Professor", "Super", "Mega", "Ultra", "Iron", "Shadow", "Star", "Night"]
CORES = ["Thunder", "Storm", "Flame", "Frost", "Shadow", "Light", "Quantum", "Cosmic", "Titan", "Blaze", "Echo", "Nova"]
SUFFIXES = ["Man", "Woman", "Boy", "Girl", "Knight", "Guardian", "Force", "Blade", "Wing", "Strike"]
POWERS = ["flight and super strength", "teleportation", "time manipulation", "invisibility",
    "telekinesis", "healing factor", "energy blasts", "shapeshifting", "super speed",
    "mind reading", "control over fire", "control over ice", "sonic scream", "force fields"]
ORIGINS = ["a lab accident", "an alien meteor", "a secret experiment", "a lightning strike",
    "an ancient artefact", "a radioactive spider bite", "a hidden alien heritage", "a magic amulet"]

def generate(count=5, seed=None):
    if seed is not None:
        random.seed(seed)
    heroes = []
    for _ in range(count):
        name = f"{random.choice(PREFIXES)} {random.choice(CORES)}{random.choice(SUFFIXES)}"
        heroes.append({"name": name, "power": random.choice(POWERS), "origin": random.choice(ORIGINS)})
    return heroes

def main():
    p = argparse.ArgumentParser(description="Generate original superheroes.")
    p.add_argument("--count", type=int, default=5)
    p.add_argument("--seed", type=int, default=None)
    args = p.parse_args()
    print("Superhero Name Generator\n" + "-" * 45)
    for i, h in enumerate(generate(args.count, args.seed), 1):
        print(f"{i}. {h['name']}")
        print(f"   Power: {h['power']}")
        print(f"   Origin: {h['origin']}")

if __name__ == "__main__":
    main()
