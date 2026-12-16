# Gurux DLMS Python console client

Use Python 3.10 or later. Visual Studio selects the project's `.venv` when present.
To install DLMS and DeviceAccess from local checkouts alongside the packages from PyPI,
run these commands in PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install ../Gurux.DLMS.python ../../Gurux.DLMS.DeviceAccess.Python -r requirements.txt
python main.py --help
```

## Read a meter

Replace the example addresses, authentication and transport settings with the
values configured on the meter. Options are case-sensitive.

```powershell
python main.py -h localhost -p 4063 -i WRAPPER -c 1 -s 1 -a Low -P Gurux
python main.py -S COM1:9600:8None1 -i HDLC -c 16 -s 1
python main.py -h localhost -p 4063 -i WRAPPER -g "0.0.1.0.0.255:2;1.0.1.8.0.255:2" -o meter.xml
```

Without `-g`, the client reads accessible attributes except profile buffers.
Use a separate XML file for each meter and configuration. Remove a stale cache
to discover the association again. Use `-x` for the timeout in milliseconds,
`-z` for the delay after opening the transport and `-t Verbose` for packet
traces. Traces may contain credentials.

The client uses Gurux DeviceAccess for the association, reads, invocation
counter, certificate operations and cleanup. HighECDSA prompts for a client
private key and a meter certificate in PEM format. The `-N` operation uses
the DeviceAccess certificate service and imports certificates into the meter.

## General signing

Gurux DLMS handles ECDSA signing and verification, reads unencrypted PKCS #8
or SEC 1 EC private keys, and extracts the public key from a trusted X.509 certificate.
Select `-K GeneralSigning -V Suite1` for P-256 or
`-K GeneralSigning -V Suite2` for P-384. The client prompts for the unencrypted
client private key and a trusted meter certificate in PEM format. The supplied
certificate is the verification key. The example does not validate its chain.

```powershell
python main.py -h localhost -p 4063 -i WRAPPER -K GeneralSigning -V Suite1 -T $clientTitle -M $meterTitle -g "0.0.1.0.0.255:2"
```

Set the PowerShell variables to the two 8-byte hexadecimal system titles.
Use `-C AuthenticationEncryption` with `-A`, `-B` and an invocation counter
to encrypt and sign. Suite2 uses 32-byte symmetric keys. Suite0 and Suite1
use 16-byte keys.

## Protected broadcast

Set the destination with `-s`, the broadcast block cipher key with `-b` and
the service class with `-R`. The broadcast key is distinct from the ordinary
block cipher key (`-B`). Dedicated keys (`-D`) cannot be used for protected
broadcast. Use the actual meter configuration and a fresh invocation counter
for every transmission. The client increments the counter in memory only.

```powershell
python main.py -h $hostName -p 4063 -u -i WRAPPER -s $broadcastAddress -R UnConfirmed -C AuthenticationEncryption -T $clientTitle -A $authenticationKey -b $broadcastKey -F $counter -o meter.xml -g "0.0.1.0.0.255:2"
```

`-R UnConfirmed` uses a pre-established association. Create the XML cache
first using a normal read against a representative meter. The client looks up
the selected attributes locally, sends each request once and closes without
waiting for values. Omit `-a` and `-v` in this mode. `-R Confirmed` uses
the normal association and response workflow. CoAP remains unavailable.

Exit codes are 0 for success or help, 1 for errors and 130 for cancellation.
