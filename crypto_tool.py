import streamlit as st
from cryptography.fernet import Fernet
import base64

# Create a proper Fernet key (32 bytes encoded as base64)
FIXED_KEY = base64.urlsafe_b64encode(b'12345678901234567890123456789012')

def encrypt_file(file):
    try:
        content = file.read()
        fernet = Fernet(FIXED_KEY)
        return fernet.encrypt(content)
    except Exception as e:
        st.error(f"Encryption failed: {str(e)}")
        return None

def decrypt_file(file):
    try:
        content = file.read()
        fernet = Fernet(FIXED_KEY)
        return fernet.decrypt(content)
    except Exception as e:
        st.error(f"Decryption failed: {str(e)}")
        return None

def main():
    st.set_page_config(page_title="Crypto Tool", layout="wide")
    st.title("🔐 Crypto Tool")
    st.markdown("---")

    # Sidebar with improved UI
    st.sidebar.markdown("## 🔐 Crypto Tool")
    page = st.sidebar.radio("Navigate to:", ["🏠 Home", "🔒 Encrypt", "🔓 Decrypt"])

    # --- Home Page ---
    if page == "🏠 Home":
        st.header("Welcome to Crypto Tool 🛡️")
        st.markdown("""
        This app allows you to securely **Encrypt** and **Decrypt** text files using **AES-256**.

        🔐 **Encryption**: Upload a text file and encrypt it.

        🔓 **Decryption**: Upload an encrypted text file and decrypt it.
        
        ---
        """)
        st.caption("© 2025 - Mariam Salah | Built with ❤️")

    # --- Encryption Page ---
    elif page == "🔒 Encrypt":
        st.header("🔒 Encrypt a File using AES-256")
        uploaded_file = st.file_uploader("Upload a text file to encrypt", type=["txt"])
        
        if uploaded_file is not None:
            if st.button("🔒 Encrypt File"):
                with st.spinner("Encrypting file..."):
                    encrypted = encrypt_file(uploaded_file)
                    if encrypted:
                        st.success("File encrypted successfully using AES-256!")
                        st.download_button(
                            "📥 Download Encrypted File", 
                            encrypted, 
                            file_name=f"encrypted_{uploaded_file.name}.bin", 
                            mime="application/octet-stream"
                        )

    # --- Decryption Page ---
    elif page == "🔓 Decrypt":
        st.header("🔓 Decrypt a File using AES-256")
        uploaded_file = st.file_uploader("Upload an encrypted file", type=["bin"])
        
        if uploaded_file is not None:
            if st.button("🔓 Decrypt File"):
                with st.spinner("Decrypting file..."):
                    decrypted = decrypt_file(uploaded_file)
                    if decrypted:
                        st.success("File decrypted successfully!")
                        st.download_button(
                            "📥 Download Decrypted File", 
                            decrypted, 
                            file_name=f"decrypted_{uploaded_file.name.replace('.bin', '')}", 
                            mime="application/octet-stream"
                        )

if __name__ == "__main__":
    main()