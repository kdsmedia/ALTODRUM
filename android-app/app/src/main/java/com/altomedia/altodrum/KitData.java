package com.altomedia.altodrum;

/** Dibuat oleh tools/render_kit.py; jangan diubah manual. */
final class KitData {
    static final String[] NAMES = {"ACOUSTIC ROCK", "HARD ROCK", "HEAVY METAL", "JAZZ", "POP", "FUNK", "ELECTRONIC", "LATIN", "DANGDUT", "STUDIO CUSTOM"};
    /** Per kit: gambar untuk pad 0-9, lalu gambar tiang. */
    static final int[][] ART = {
        {R.drawable.rock_kick, R.drawable.rock_snare, R.drawable.rock_tom, R.drawable.rock_tom, R.drawable.rock_tom, R.drawable.rock_floor, R.drawable.rock_hattop, R.drawable.rock_hatbottom, R.drawable.rock_crash, R.drawable.rock_ride, R.drawable.hw_chrome},
        {R.drawable.hard_kick, R.drawable.hard_snare, R.drawable.hard_tom, R.drawable.hard_tom, R.drawable.hard_tom, R.drawable.hard_floor, R.drawable.hard_hattop, R.drawable.hard_hatbottom, R.drawable.hard_crash, R.drawable.hard_ride, R.drawable.hw_chrome},
        {R.drawable.metal_kick, R.drawable.metal_snare, R.drawable.metal_tom, R.drawable.metal_tom, R.drawable.metal_tom, R.drawable.metal_floor, R.drawable.metal_hattop, R.drawable.metal_hatbottom, R.drawable.metal_crash, R.drawable.metal_ride, R.drawable.hw_black},
        {R.drawable.jazz_kick, R.drawable.jazz_snare, R.drawable.jazz_tom, R.drawable.jazz_tom, R.drawable.jazz_tom, R.drawable.jazz_floor, R.drawable.jazz_hattop, R.drawable.jazz_hatbottom, R.drawable.jazz_crash, R.drawable.jazz_ride, R.drawable.hw_chrome},
        {R.drawable.pop_kick, R.drawable.pop_snare, R.drawable.pop_tom, R.drawable.pop_tom, R.drawable.pop_tom, R.drawable.pop_floor, R.drawable.pop_hattop, R.drawable.pop_hatbottom, R.drawable.pop_crash, R.drawable.pop_ride, R.drawable.hw_chrome},
        {R.drawable.funk_kick, R.drawable.funk_snare, R.drawable.funk_tom, R.drawable.funk_tom, R.drawable.funk_tom, R.drawable.funk_floor, R.drawable.funk_hattop, R.drawable.funk_hatbottom, R.drawable.funk_crash, R.drawable.funk_ride, R.drawable.hw_gold},
        {R.drawable.electro_kick, R.drawable.electro_snare, R.drawable.electro_tom, R.drawable.electro_tom, R.drawable.electro_tom, R.drawable.electro_floor, R.drawable.electro_hattop, R.drawable.electro_hatbottom, R.drawable.electro_crash, R.drawable.electro_ride, R.drawable.hw_rack},
        {R.drawable.latin_kick, R.drawable.latin_snare, R.drawable.latin_tom, R.drawable.latin_tom, R.drawable.latin_tom3, R.drawable.latin_floor, R.drawable.latin_hattop, R.drawable.latin_hatbottom, R.drawable.latin_crash, R.drawable.latin_ride, R.drawable.hw_chrome},
        {R.drawable.dangdut_kick, R.drawable.dangdut_snare, R.drawable.dangdut_tom, R.drawable.dangdut_tom, R.drawable.dangdut_tom, R.drawable.dangdut_floor, R.drawable.dangdut_hattop, R.drawable.dangdut_hatbottom, R.drawable.dangdut_crash, R.drawable.dangdut_ride, R.drawable.hw_gold},
        {R.drawable.studio_kick, R.drawable.studio_snare, R.drawable.studio_tom, R.drawable.studio_tom, R.drawable.studio_tom, R.drawable.studio_floor, R.drawable.studio_hattop, R.drawable.studio_hatbottom, R.drawable.studio_crash, R.drawable.studio_ride, R.drawable.hw_gold},
    };
    /** Per kit dan pad: x, y, rx, ry pada panggung. */
    static final float[][][] PADS = {
        {{580, 328, 98, 98}, {372, 318, 96, 58}, {392, 172, 82, 48}, {580, 172, 82, 48}, {768, 172, 82, 48}, {795, 314, 100, 60}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 100, 100}, {368, 316, 96, 58}, {392, 172, 82, 48}, {580, 172, 82, 48}, {768, 172, 82, 48}, {804, 300, 104, 62}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 80, 80}, {322, 316, 96, 58}, {392, 172, 82, 48}, {580, 172, 82, 48}, {768, 172, 82, 48}, {842, 312, 100, 60}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 80, 80}, {376, 318, 90, 54}, {392, 172, 72, 43}, {580, 172, 72, 43}, {768, 172, 72, 43}, {788, 316, 88, 54}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 98, 98}, {372, 318, 96, 58}, {392, 172, 82, 48}, {580, 172, 82, 48}, {768, 172, 82, 48}, {795, 314, 100, 60}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 98, 98}, {372, 318, 96, 58}, {392, 172, 82, 48}, {580, 172, 82, 48}, {768, 172, 82, 48}, {795, 314, 100, 60}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 90, 90}, {372, 318, 96, 58}, {392, 172, 82, 48}, {580, 172, 82, 48}, {768, 172, 82, 48}, {795, 314, 100, 60}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 88, 88}, {372, 318, 96, 58}, {392, 172, 74, 44}, {580, 172, 74, 44}, {768, 172, 74, 44}, {800, 300, 84, 52}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 92, 92}, {372, 318, 96, 58}, {392, 172, 74, 44}, {580, 172, 74, 44}, {768, 172, 74, 44}, {798, 300, 88, 54}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
        {{580, 328, 98, 98}, {372, 318, 96, 58}, {392, 172, 82, 48}, {580, 172, 82, 48}, {768, 172, 82, 48}, {795, 314, 100, 60}, {140, 218, 102, 46}, {140, 240, 102, 46}, {215, 112, 122, 56}, {950, 128, 138, 62}},
    };
    static final boolean[] TWIN = {false, false, true, false, false, false, false, false, false, false};
    static final boolean[] DARK_HEAD = {false, false, true, false, false, false, true, false, false, false};
    static final boolean[] DARK_CYMBAL = {false, false, false, false, false, false, true, false, false, false};
    static final int[] FLOOR = {0xFF341E22, 0xFF161E34, 0xFF260E0C, 0xFF2E2418, 0xFF3A2236, 0xFF2C1636, 0xFF0A1E2A, 0xFF382212, 0xFF103020, 0xFF281E16};
}
