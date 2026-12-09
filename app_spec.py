# Copyright (c) 2026 Gerad Smith. All rights reserved.
# Personal, non-commercial and teaching use only. See LICENSE.
"""Sky Moons's settings for sharedcore (the app's identity; the languages are in languages/)."""
from sharedcore.appspec import AppSpec

SPEC = AppSpec(
    app='Sky Moons', slug='skymoons', prefix='SKYMOONS', port=8525,
    install_folder='SkyMoonsApp', data_folder='SkyMoons',
    icon=r'assets\sky_moons.ico', shortcut='Sky Moons.lnk',
    data_dirs={'SKYMOONS_EPHEM_CACHE': ('cache', 'ephem')},
    clear_title='downloaded copy of the astronomy file',
    clear_text=('Sky Moons keeps nothing about you on this computer. The only thing it may store here is a '
                'downloaded copy of the NASA JPL astronomy file (de440s.bsp, about 33 MB), and only if the copy in '
                'the program folder is missing. Deleting it is safe: it is downloaded again when needed.'),
)
