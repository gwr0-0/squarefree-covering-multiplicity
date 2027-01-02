/* Integer loops for check.py. The caller checks dimensions and overflow bounds. */
#include <stdint.h>
#include <limits.h>

enum { POINTS = 109, ORBITS = 17, LINES = 729, ALLOCS = 3375, WORDS = 53 };
typedef int64_t Cost;
typedef uint64_t Word;
typedef struct { int point, hits; } Site;
typedef struct { Cost change, bonus; } Gain;

static inline Cost maximum(Cost a, Cost b) { return a > b ? a : b; }

/* One selection of the three planes. Enumerate the 9^3 triples of lines.
   A line and the final point each add four matches. */
static Cost price(const Cost fee[ORBITS][29], const int32_t planes[POINTS],
                  const int32_t orbit[POINTS], const Site lines[LINES][POINTS],
                  const int length[LINES]) {
    Gain gain[POINTS][4];
    Cost base = 0, bonus = 0, best = 0;
    for (int i = 0; i < POINTS; ++i) {
        const Cost *f = fee[orbit[i]] + planes[i];
        base += f[0];
        bonus = maximum(bonus, f[4] - f[0]);
        for (int j = 1; j <= 3; ++j) {
            gain[i][j].change = f[4*j] - f[0];
            gain[i][j].bonus = f[4*j+4] - f[4*j];
        }
    }
    for (int t = 0; t < LINES; ++t) {
        /* Keep the pre-line bonus as an upper bound even at touched points.
           Rounding upward need not preserve convexity of the increments. */
        Cost value = base, point = bonus;
        for (int k = 0; k < length[t]; ++k) {
            Site s = lines[t][k];
            Gain g = gain[s.point][s.hits];
            value += g.change;
            point = maximum(point, g.bonus);
        }
        best = maximum(best, value + point);
    }
    return best;
}

/* Store 1023 direction maxima followed by the three allocation price lists.
   For the three observed directions the corresponding maximum is set to zero. */
void prices(const int32_t hits[LINES][POINTS], const int32_t orbit[POINTS],
            const int32_t planes[ALLOCS][POINTS], const int32_t corners[27],
            const Cost fee[1023][ORBITS][29], Cost *out) {
    Site lines[LINES][POINTS];
    int length[LINES] = {0};
    for (int t = 0; t < LINES; ++t)
        for (int i = 0; i < POINTS; ++i)
            if (hits[t][i]) lines[t][length[t]++] = (Site){i, hits[t][i]};
    int offset = 1023;
    for (int j = 0; j < 1023; ++j) {
        Cost best = 0;
        if (j == 0 || j == 1 || j == 3) {
            for (int k = 0; k < ALLOCS; ++k)
                out[offset++] = price(fee[j], planes[k], orbit, lines, length);
        } else {
            for (int k = 0; k < 27; ++k)
                best = maximum(best, price(fee[j], planes[corners[k]], orbit, lines, length));
        }
        out[j] = best;
    }
}

static int lower_bound(const Cost *row, Cost value) {
    int a = 0, b = ALLOCS;
    while (a < b) {
        int m = (a + b) / 2;
        if (row[m] < value) a = m + 1;
        else b = m;
    }
    return a;
}

/* Fix two lists of plane counts. Intersect the sets of allowed third lists.
   suffix[k][a] contains the allocation indices with rank >= a in row k.
   The sentinel rank ALLOCS has an empty bitset. */
Cost survivors(int tables, const Cost need[][ALLOCS], const Cost second[][ALLOCS],
               const Cost sorted_third[][ALLOCS], const Word suffix[][ALLOCS+1][WORDS]) {
    Cost count = 0;
    for (int i = 0; i < ALLOCS; ++i) {
        for (int j = 0; j < ALLOCS; ++j) {
            Word alive[WORDS];
            for (int b = 0; b < WORDS; ++b) alive[b] = UINT64_MAX;
            for (int k = 0; k < tables; ++k) {
                Cost bound = need[k][i] - second[k][j];
                int rank = lower_bound(sorted_third[k], bound);
                Word any = 0;
                for (int b = 0; b < WORDS; ++b) {
                    alive[b] &= suffix[k][rank][b];
                    any |= alive[b];
                }
                if (!any) break;
            }
            for (int b = 0; b < WORDS; ++b) count += __builtin_popcountll(alive[b]);
        }
    }
    return count;
}
