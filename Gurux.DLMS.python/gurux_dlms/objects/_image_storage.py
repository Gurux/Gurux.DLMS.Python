"""Bounded, durable server-side image staging for GXDLMSImageTransfer."""
import json,os
from pathlib import Path
from ..enums import ErrorCode
from .enums.ImageTransferStatus import ImageTransferStatus as Status
from .GXDLMSImageActivateInfo import GXDLMSImageActivateInfo

class ImageStorage:
    def __init__(self,owner,directory,maximum,verify=None,activate=None):
        if not 0<maximum<=0x7FFFFFFF:raise ValueError('Invalid image capacity')
        self.owner=owner;self.directory=Path(directory);self.directory.mkdir(parents=True,exist_ok=True)
        self.maximum=maximum;self.verify=verify;self.activate=activate
        self.image=self.directory/'image.bin';self.checkpoint=self.directory/'transfer.json'
        self.identifier=b'';self.size=0;self.bits=[]
        if self.checkpoint.exists():
            if self.checkpoint.stat().st_size>maximum+4096:raise ValueError('Invalid image checkpoint')
            saved=json.loads(self.checkpoint.read_text())
            self.identifier=bytes.fromhex(saved['identifier']);self.size=saved['size'];self.bits=saved['bits'];block=saved['blockSize'];status=saved['status']
            if not isinstance(self.size,int) or not 0<self.size<=maximum or not 0<block<=maximum or not 0<len(self.identifier)<=255 or len(self.bits)!=(self.size+block-1)//block or any(type(bit) is not bool for bit in self.bits) or status not in range(1,8) or self.image.stat().st_size!=self.size:raise ValueError('Invalid image checkpoint')
            owner.image_block_size=block;owner.image_transfer_status=Status(status);self.sync()
    def sync(self):
        self.owner.image_transferred_blocks_status=''.join('1' if bit else '0' for bit in self.bits)
        self.owner.image_first_not_transferred_block_number=next((i for i,bit in enumerate(self.bits) if not bit),len(self.bits))
        self.owner.image_size=self.size
        item=GXDLMSImageActivateInfo();item.identification=self.identifier;item.size=self.size
        self.owner.image_activate_info=[item]
    def save(self):
        self.sync();temporary=self.checkpoint.with_suffix('.tmp')
        with open(temporary,'w') as stream:
            json.dump(dict(identifier=self.identifier.hex(),size=self.size,bits=self.bits,blockSize=self.owner.image_block_size,status=int(self.owner.image_transfer_status)),stream)
            stream.flush();os.fsync(stream.fileno())
        os.replace(temporary,self.checkpoint)
    def invoke(self,event):
        o=self.owner
        try:
            if not o.image_transfer_enabled:raise ValueError('Transfer disabled')
            if event.index==1:
                identifier,size=event.parameters
                if not isinstance(identifier,(bytes,bytearray)) or not 0<len(identifier)<=255 or not isinstance(size,int) or not 0<size<=self.maximum or not 0<o.image_block_size<=self.maximum:raise ValueError('Invalid image initiate')
                if bytes(identifier)!=self.identifier or size!=self.size:
                    self.identifier=bytes(identifier);self.size=size;self.bits=[False]*((size+o.image_block_size-1)//o.image_block_size)
                    with open(self.image,'wb') as stream:stream.truncate(size);stream.flush();os.fsync(stream.fileno())
                o.image_transfer_status=Status.IMAGE_TRANSFER_INITIATED;self.save()
            elif event.index==2:
                index,data=event.parameters
                if o.image_transfer_status!=Status.IMAGE_TRANSFER_INITIATED or not isinstance(index,int) or not 0<=index<len(self.bits) or not isinstance(data,(bytes,bytearray)) or len(data)!=min(o.image_block_size,self.size-index*o.image_block_size):raise ValueError('Invalid image block')
                with open(self.image,'r+b') as stream:
                    stream.seek(index*o.image_block_size)
                    if self.bits[index]:
                        if stream.read(len(data))!=data:raise ValueError('Conflicting duplicate block')
                    else:stream.write(data);stream.flush();os.fsync(stream.fileno())
                self.bits[index]=True;self.save()
            elif event.index==3:
                if not self.bits or not all(self.bits) or self.verify is None:raise ValueError('Image not ready or no verifier')
                o.image_transfer_status=Status.IMAGE_VERIFICATION_INITIATED;self.save()
                valid=bool(self.verify(self.image,self.size))
                o.image_transfer_status=Status.IMAGE_VERIFICATION_SUCCESSFUL if valid else Status.IMAGE_VERIFICATION_FAILED;self.save()
                if not valid:raise ValueError('Image verification failed')
            elif event.index==4:
                if o.image_transfer_status!=Status.IMAGE_VERIFICATION_SUCCESSFUL or self.activate is None:raise ValueError('Image not verified or no installer')
                o.image_transfer_status=Status.IMAGE_ACTIVATION_INITIATED;self.save()
                valid=bool(self.activate(self.image,self.size))
                o.image_transfer_status=Status.IMAGE_ACTIVATION_SUCCESSFUL if valid else Status.IMAGE_ACTIVATION_FAILED;self.save()
                if not valid:raise ValueError('Image activation failed')
            else:raise ValueError('Invalid image method')
        except (ValueError,TypeError,IndexError,OSError):event.error=ErrorCode.READ_WRITE_DENIED
        return None
