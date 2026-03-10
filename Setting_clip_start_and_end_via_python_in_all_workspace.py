## Setting clip start and end via python in all workspaces##


## With indent

import bpy
from bpy import data as D

min_clip = 1
max_clip = 500
for workspace in D.workspaces:
    for screen in workspace.screens:
        for area in screen.areas:
            if area.type == 'VIEW_3D':
                for space in area.spaces:
                    if space.type == 'VIEW_3D':
                        space.clip_start = min_clip
                        space.clip_end = max_clip



## Without indent

min_clip = 1
max_clip = 500
screens = (s for w in D.workspaces for s in w.screens)
V3Dareas = (a for s in screens for a in s.areas if a.type=='VIEW_3D')
V3Dspaces = (s for a in V3Dareas for s in a.spaces if s.type=='VIEW_3D')
for space in V3Dspaces:
    space.clip_start = min_clip
    space.clip_end = max_clip