import os

Import("env")

platform = env.PioPlatform()
esp32_libs = platform.get_package_dir("framework-arduinoespressif32-esp32-libs")
if esp32_libs:
    extra_inc = [
        os.path.join(esp32_libs, "include", "xtensa", "esp32", "include"),
        os.path.join(esp32_libs, "dio_qspi", "include"),
    ]
    for p in extra_inc:
        if os.path.isdir(p):
            env.Append(CPPPATH=[p])
            env.Append(ASFLAGS=[f"-I{p}"])
            env.Append(ASPPFLAGS=[f"-I{p}"])
