"""Run after `npx cap add android`: adds the exact-alarm permission and a notification icon."""
import pathlib, re
root = pathlib.Path('android/app/src/main')
mf = root / 'AndroidManifest.xml'
s = mf.read_text()
if 'USE_EXACT_ALARM' not in s:
    s = s.replace('</manifest>', '    <uses-permission android:name="android.permission.USE_EXACT_ALARM" />\n</manifest>')
    mf.write_text(s)
d = root / 'res' / 'drawable'
d.mkdir(parents=True, exist_ok=True)
(d / 'ic_stat_planner.xml').write_text('''<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFFFF"
        android:pathData="M19,4h-1V2h-2v2H8V2H6v2H5C3.9,4 3,4.9 3,6v14c0,1.1 0.9,2 2,2h14c1.1,0 2,-0.9 2,-2V6C21,4.9 20.1,4 19,4zM19,20H5V10h14V20zM10.5,18l-3,-3l1.4,-1.4l1.6,1.6l4.6,-4.6L16.5,12L10.5,18z"/>
</vector>
''')
print('patched')
