@echo off

REM Desconectar unidades si existen
net use P: /delete /y >nul 2>&1
net use R: /delete /y >nul 2>&1
net use S: /delete /y >nul 2>&1

REM Crear conexiones
net use P: \\10.11.1.4\datasul$
net use R: \\10.11.1.4\reportes
net use S: \\10.11.22.34\edocfiles

REM Ejecutar Datasul
start "" P:\dlc117_32\bin\prowin32.exe ^
-basekey "ini" ^
-ininame P:\SCRIPTS\WXP\ems2-local32.ini ^
-pf P:\SCRIPTS\WXP\Ems.pf ^
-pf P:\SCRIPTS\WXP\Pachisa\Produccion\Ems2mult.pf ^
-p P:\SCRIPTS\WXP\ems2alias.p ^
-param MAN

exit