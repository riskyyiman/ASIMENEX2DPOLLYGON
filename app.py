class IntersectionVertex:
    def __init__(self, name, prev_loc, curr_loc):
        self.name = name
        # Lokasi relatif terhadap interior poligon lainnya ('in', 'out', atau 'on')
        self.prev_loc = prev_loc 
        self.curr_loc = curr_loc
        self.flag = None # Akan diisi 'en' atau 'ex'

def apply_fixed_clipper_rule(vertices):
    """
    Mengimplementasikan RULE dari Section 3 paper:
    Aturan penandaan untuk clipper (poligon merah).
    """
    for v in vertices:
        # Rule: in, out dan in, on ditandai 'ex' 
        if v.prev_loc == 'in' and (v.curr_loc == 'out' or v.curr_loc == 'on'):
            v.flag = 'ex'
        
        # Rule: out, in dan on, in ditandai 'en' 
        elif v.curr_loc == 'in' and (v.prev_loc == 'out' or v.prev_loc == 'on'):
            v.flag = 'en'
        
        # Rule: Selain itu tidak diberi tanda 
        else:
            v.flag = None

    return vertices

# Contoh Kasus dari Gambar 3 di Paper
test_cases = [
    IntersectionVertex("in, out on_con", "in", "on"), # Bagian awal trial
    IntersectionVertex("out, in on_con", "on", "in"), # Bagian akhir trial
    IntersectionVertex("in, in on_opp", "in", "on"),  # Rule 3 & 4
    IntersectionVertex("out, out", "out", "out")      # Trivial trial
]

marked_vertices = apply_fixed_clipper_rule(test_cases)

print(f"{'Kasus':<20} | {'Prev':<5} | {'Curr':<5} | {'Flag':<5}")
print("-" * 45)
for v in marked_vertices:
    print(f"{v.name:<20} | {v.prev_loc:<5} | {v.curr_loc:<5} | {str(v.flag):<5}")