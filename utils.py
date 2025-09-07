# utils.py
import pickle, os, numpy as np

MODEL_PATH = os.path.join('models','isolation_forest.pkl')

def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError('Model file not found. Run `python model.py` to train and save the model.')
    with open(MODEL_PATH,'rb') as f:
        clf = pickle.load(f)
    return clf

def packet_to_features(pkt):
    # Extract a small feature vector from a scapy packet
    # Features: pkt_len, src_port, dst_port, proto_num, ttl
    try:
        pkt_len = len(pkt)
        proto_num = 0
        src_port = 0
        dst_port = 0
        ttl = 0
        if pkt.haslayer('IP'):
            ip = pkt['IP']
            proto_num = int(ip.proto)
            ttl = int(ip.ttl or 0)
            src = ip.src
            dst = ip.dst
        # TCP/UDP
        if pkt.haslayer('TCP'):
            tcp = pkt['TCP']
            src_port = int(tcp.sport)
            dst_port = int(tcp.dport)
        elif pkt.haslayer('UDP'):
            udp = pkt['UDP']
            src_port = int(udp.sport)
            dst_port = int(udp.dport)
        return [float(pkt_len), float(src_port), float(dst_port), float(proto_num), float(ttl)]
    except Exception as e:
        return [0.0,0.0,0.0,0.0,0.0]
