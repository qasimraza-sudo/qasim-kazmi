normal = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+-=()"

sub_s = "ₐBCDₑFGhᵢⱼₖₗₘₙOₚQᵣₛₜᵤᵥwₓYZₐbcde𝆥ghᵢⱼklₘₙOₚqᵣₛₜᵤᵥwₓyz₀₁₂₃₄₅₆₇₈₉₊₋₌₍₎"

trans_table = str.maketrans(normal, sub_s)

text = "H2O + CO2 = C6H12O6"
result = text.translate(trans_table)

print(result)
