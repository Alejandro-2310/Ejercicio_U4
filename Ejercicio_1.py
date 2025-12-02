from pyDatalog import pyDatalog

pyDatalog.create_terms('padre, madre, abuelo, abuela, hermano, tio, X, Y, Z')


+padre('carlos', 'jose')
+padre('carlos', 'marco')

+madre('ana', 'jose')
+madre('ana', 'marco')

+madre('jose', 'luis')
+madre('jose', 'nora')

+padre('ramon', 'luis')
+padre('ramon', 'nora')


abuelo(X, Y) <= padre(X, Z) & padre(Z, Y)
abuelo(X, Y) <= padre(X, Z) & madre(Z, Y)


abuela(X, Y) <= madre(X, Z) & padre(Z, Y)
abuela(X, Y) <= madre(X, Z) & madre(Z, Y)


hermano(X, Y) <= padre(Z, X) & padre(Z, Y) & (X != Y)
hermano(X, Y) <= madre(Z, X) & madre(Z, Y) & (X != Y)


tio(X, Y) <= hermano(X, Z) & padre(Z, Y)
tio(X, Y) <= hermano(X, Z) & madre(Z, Y)


print("=== ABUELOS de Luis ===")
print(abuelo(X, 'luis'))

print("\n=== ABUELAS de Luis ===")
print(abuela(X, 'luis'))

print("\n=== HERMANOS de Luis ===")
print(hermano(X, 'luis'))

print("\n=== TÍOS de Luis ===")
print(tio(X, 'luis'))
