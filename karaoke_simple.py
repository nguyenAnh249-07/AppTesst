#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import time
import sys
import os
import pygame
from pathlib import Path
import subprocess
import json

class Colors:
    """Màu sắc cho terminal"""
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    OKRED = '\033[91m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    
    # Thêm màu mới cho hiệu ứng
    BRIGHT_WHITE = '\033[97m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_GREEN = '\033[92m'
    
    # Background colors
    BG_BLACK = '\033[40m'
    BG_RED = '\033[41m'
    BG_GREEN = '\033[42m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'
    BG_MAGENTA = '\033[45m'
    BG_CYAN = '\033[46m'
    BG_WHITE = '\033[47m'
    
    # Hiệu ứng
    BLINK = '\033[5m'
    REVERSE = '\033[7m'
    UNDERLINE = '\033[4m'

class LyricLine:
    """Class để lưu trữ một dòng lời với timing"""
    def __init__(self, text, start_time, end_time=None):
        self.text = text
        self.start_time = start_time
        self.end_time = end_time or start_time + 3

class TimedLyrics:
    """Class quản lý lời bài hát với timing"""
    def __init__(self):
        self.lyrics = []
        
    def add_line(self, text, start_time, duration=3.0):
        """Thêm một dòng lời"""
        end_time = start_time + duration
        self.lyrics.append(LyricLine(text, start_time, end_time))
        
    def get_current_line(self, current_time):
        """Lấy dòng lời hiện tại"""
        for line in self.lyrics:
            if line.start_time <= current_time < line.end_time:
                return line
        return None

class WhisperSRT:
    """Class tạo SRT từ Whisper"""
    
    def __init__(self):
        self.whisper_available = self.check_whisper()
    
    def check_whisper(self):
        """Kiểm tra xem whisper có được cài đặt không"""
        try:
            result = subprocess.run(['whisper', '--help'], 
                                  capture_output=True, text=True, timeout=10)
            return result.returncode == 0
        except:
            return False
    
    def install_whisper(self):
        """Hướng dẫn cài đặt whisper"""
        print(f"\n{Colors.WARNING}📦 CẦN CÀI ĐẶT WHISPER:{Colors.ENDC}")
        print(f"Chạy lệnh sau để cài đặt:")
        print(f"{Colors.OKCYAN}pip install openai-whisper{Colors.ENDC}")
        print(f"\nHoặc:")
        print(f"{Colors.OKCYAN}pip3 install openai-whisper{Colors.ENDC}")
        print(f"\n{Colors.DIM}Sau khi cài xong, chạy lại ứng dụng{Colors.ENDC}")
    
    def generate_srt_from_audio(self, audio_file, output_srt=None):
        """Tạo file SRT từ file âm thanh bằng Whisper"""
        if not self.whisper_available:
            print(f"{Colors.FAIL}❌ Whisper chưa được cài đặt!{Colors.ENDC}")
            self.install_whisper()
            return None
        
        if not output_srt:
            # Tạo tên file SRT từ tên file âm thanh
            base_name = os.path.splitext(audio_file)[0]
            output_srt = f"{base_name}.srt"
        
        print(f"\n{Colors.HEADER}🎤 WHISPER - TẠO SRT TỰ ĐỘNG{Colors.ENDC}")
        print("=" * 50)
        print(f"📁 File âm thanh: {os.path.basename(audio_file)}")
        print(f"📄 File SRT sẽ tạo: {os.path.basename(output_srt)}")
        
        # Chọn model Whisper
        print(f"\n{Colors.OKCYAN}🤖 CHỌN MODEL WHISPER:{Colors.ENDC}")
        print(f"{Colors.OKGREEN}1.{Colors.ENDC} tiny (nhanh nhất, độ chính xác thấp)")
        print(f"{Colors.OKGREEN}2.{Colors.ENDC} base (cân bằng)")
        print(f"{Colors.OKGREEN}3.{Colors.ENDC} small (chính xác hơn)")
        print(f"{Colors.OKGREEN}4.{Colors.ENDC} medium (chính xác cao)")
        print(f"{Colors.OKGREEN}5.{Colors.ENDC} large (chính xác nhất, chậm nhất)")
        
        model_choices = {
            '1': 'tiny',
            '2': 'base', 
            '3': 'small',
            '4': 'medium',
            '5': 'large'
        }
        
        try:
            choice = input(f"\n{Colors.OKCYAN}Chọn model (1-5, mặc định 2): {Colors.ENDC}") or '2'
            model = model_choices.get(choice, 'base')
            
            print(f"\n{Colors.OKGREEN}✓ Sử dụng model: {model}{Colors.ENDC}")
            
            # Chạy Whisper
            print(f"\n{Colors.WARNING}🔄 Đang xử lý bằng Whisper... (có thể mất vài phút){Colors.ENDC}")
            
            cmd = [
                'whisper', 
                audio_file,
                '--model', model,
                '--output_format', 'srt',
                '--language', 'vi',  # Tiếng Việt
                '--output_dir', os.path.dirname(output_srt) or '.'
            ]
            
            # Chạy whisper
            result = subprocess.run(cmd, capture_output=True, text=True)
            
            if result.returncode == 0:
                # Whisper tạo file với tên khác, cần đổi tên
                whisper_output = os.path.splitext(audio_file)[0] + '.srt'
                if os.path.exists(whisper_output) and whisper_output != output_srt:
                    os.rename(whisper_output, output_srt)
                
                if os.path.exists(output_srt):
                    print(f"{Colors.OKGREEN}✅ Đã tạo thành công: {os.path.basename(output_srt)}{Colors.ENDC}")
                    
                    # Hiển thị preview
                    self.preview_srt(output_srt)
                    return output_srt
                else:
                    print(f"{Colors.FAIL}❌ Không tìm thấy file SRT được tạo{Colors.ENDC}")
                    return None
            else:
                print(f"{Colors.FAIL}❌ Lỗi chạy Whisper:{Colors.ENDC}")
                print(result.stderr)
                return None
                
        except Exception as e:
            print(f"{Colors.FAIL}❌ Lỗi: {e}{Colors.ENDC}")
            return None
    
    def preview_srt(self, srt_file):
        """Hiển thị preview file SRT"""
        try:
            print(f"\n{Colors.OKCYAN}📝 PREVIEW FILE SRT:{Colors.ENDC}")
            with open(srt_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            lines = content.strip().split('\n')
            preview_lines = lines[:12]  # Hiển thị 3 subtitle đầu (4 dòng mỗi cái)
            
            print('\n'.join(preview_lines))
            
            if len(lines) > 12:
                print(f"\n{Colors.DIM}... và nhiều dòng nữa{Colors.ENDC}")
                
        except Exception as e:
            print(f"{Colors.WARNING}⚠ Không thể hiển thị preview: {e}{Colors.ENDC}")

class SimpleKaraoke:
    """Karaoke Player đơn giản"""
    def __init__(self):
        self.is_playing = False
        self.start_time = None
        self.current_song = None
        self.audio_file = None
        
        # Khởi tạo Whisper SRT
        self.whisper_srt = WhisperSRT()
        
        # Khởi tạo pygame mixer
        try:
            pygame.mixer.pre_init(frequency=44100, size=-16, channels=2, buffer=512)
            pygame.mixer.init()
            self.audio_available = True
            print(f"{Colors.OKGREEN}✓ Audio system ready{Colors.ENDC}")
        except Exception as e:
            self.audio_available = False
            print(f"{Colors.WARNING}⚠ Audio not available: {e}{Colors.ENDC}")
        
        # Kiểm tra Whisper
        if self.whisper_srt.whisper_available:
            print(f"{Colors.OKGREEN}✓ Whisper available{Colors.ENDC}")
        else:
            print(f"{Colors.WARNING}⚠ Whisper not installed{Colors.ENDC}")
    
    def clear_screen(self):
        """Xóa màn hình"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def print_centered(self, text, color=Colors.ENDC):
        """In text ở giữa màn hình"""
        try:
            terminal_width = os.get_terminal_size().columns
        except:
            terminal_width = 80
        
        # Loại bỏ ANSI codes để tính độ dài thực
        import re
        clean_text = re.sub(r'\033\[[0-9;]*m', '', text)
        padding = (terminal_width - len(clean_text)) // 2
        print(f"{' ' * padding}{color}{text}{Colors.ENDC}")
    
    def create_gradient_text(self, text, start_color, end_color):
        """Tạo hiệu ứng gradient cho text"""
        if len(text) <= 1:
            return f"{start_color}{text}{Colors.ENDC}"
        
        # Các màu gradient
        colors = [
            Colors.BRIGHT_MAGENTA,
            Colors.BRIGHT_CYAN, 
            Colors.BRIGHT_YELLOW,
            Colors.BRIGHT_GREEN,
            Colors.BRIGHT_WHITE
        ]
        
        result = ""
        for i, char in enumerate(text):
            color_index = i % len(colors)
            result += f"{colors[color_index]}{char}"
        
        return result + Colors.ENDC
    
    def create_bouncing_text(self, text, beat_progress=0):
        """Tạo hiệu ứng bouncing cho text"""
        bounce_chars = "♪♫♬♩"
        beat_char = bounce_chars[int(beat_progress * len(bounce_chars)) % len(bounce_chars)]
        
        return f"{Colors.BRIGHT_YELLOW}{beat_char} {Colors.BOLD}{Colors.BRIGHT_WHITE}{text} {Colors.BRIGHT_YELLOW}{beat_char}{Colors.ENDC}"
    
    def create_pulsing_text(self, text, pulse_phase=0):
        """Tạo hiệu ứng pulsing"""
        intensity = abs(pulse_phase % 2 - 1)  # 0 -> 1 -> 0
        
        if intensity > 0.7:
            return f"{Colors.BOLD}{Colors.BRIGHT_WHITE}{Colors.BG_MAGENTA} {text} {Colors.ENDC}"
        elif intensity > 0.4:
            return f"{Colors.BOLD}{Colors.BRIGHT_YELLOW} {text} {Colors.ENDC}"
        else:
            return f"{Colors.BRIGHT_CYAN} {text} {Colors.ENDC}"
    
    def create_rainbow_text(self, text):
        """Tạo hiệu ứng rainbow"""
        colors = [
            Colors.OKRED,
            Colors.WARNING,
            Colors.OKGREEN,
            Colors.OKCYAN,
            Colors.OKBLUE,
            Colors.HEADER
        ]
        
        result = ""
        for i, char in enumerate(text):
            if char != ' ':
                color = colors[i % len(colors)]
                result += f"{color}{char}"
            else:
                result += char
        
        return result + Colors.ENDC
    
    def create_typewriter_effect(self, text, progress):
        """Tạo hiệu ứng typewriter"""
        visible_chars = int(len(text) * progress)
        visible_text = text[:visible_chars]
        
        if visible_chars < len(text):
            cursor = f"{Colors.BLINK}|{Colors.ENDC}" if int(progress * 10) % 2 else " "
            return f"{Colors.BRIGHT_WHITE}{visible_text}{cursor}{Colors.ENDC}"
        else:
            return f"{Colors.BRIGHT_WHITE}{visible_text}{Colors.ENDC}"
    
    def create_boxed_text(self, text, style="double"):
        """Tạo khung box cho text"""
        if style == "double":
            top_left, top_right = "╔", "╗"
            bottom_left, bottom_right = "╚", "╝"
            horizontal, vertical = "═", "║"
        else:  # single
            top_left, top_right = "┌", "┐"
            bottom_left, bottom_right = "└", "┘"
            horizontal, vertical = "─", "│"
        
        width = len(text) + 4
        top_line = f"{Colors.BRIGHT_CYAN}{top_left}{horizontal * (width-2)}{top_right}{Colors.ENDC}"
        middle_line = f"{Colors.BRIGHT_CYAN}{vertical}{Colors.ENDC} {Colors.BOLD}{Colors.BRIGHT_WHITE}{text}{Colors.ENDC} {Colors.BRIGHT_CYAN}{vertical}{Colors.ENDC}"
        bottom_line = f"{Colors.BRIGHT_CYAN}{bottom_left}{horizontal * (width-2)}{bottom_right}{Colors.ENDC}"
        
        return [top_line, middle_line, bottom_line]
    
    def find_audio_files(self):
        """Tìm file âm thanh"""
        audio_extensions = ['.mp3', '.wav', '.ogg', '.m4a']
        audio_files = []
        
        try:
            for file_path in Path('.').rglob('*'):
                if file_path.suffix.lower() in audio_extensions:
                    audio_files.append(str(file_path))
        except Exception as e:
            print(f"{Colors.WARNING}⚠ Lỗi tìm file âm thanh: {e}{Colors.ENDC}")
        
        return audio_files
    
    def find_srt_files(self):
        """Tìm file SRT"""
        srt_files = []
        try:
            for file_path in Path('.').rglob('*.srt'):
                srt_files.append(str(file_path))
        except Exception as e:
            print(f"{Colors.WARNING}⚠ Lỗi tìm file SRT: {e}{Colors.ENDC}")
        return srt_files
    
    def load_audio_file(self, audio_path):
        """Tải file âm thanh"""
        if not self.audio_available:
            return False
        
        try:
            pygame.mixer.music.load(audio_path)
            self.audio_file = audio_path
            return True
        except Exception as e:
            print(f"{Colors.FAIL}✗ Lỗi tải file âm thanh: {e}{Colors.ENDC}")
            return False
    
    def start_music(self):
        """Bắt đầu phát nhạc"""
        if self.audio_available and self.audio_file:
            try:
                pygame.mixer.music.play()
                return True
            except Exception as e:
                print(f"{Colors.FAIL}✗ Lỗi phát nhạc: {e}{Colors.ENDC}")
        return False
    
    def stop_music(self):
        """Dừng nhạc"""
        if self.audio_available:
            pygame.mixer.music.stop()
    
    def import_srt(self, srt_file):
        """Nhập lời từ file SRT"""
        try:
            lyrics = []
            with open(srt_file, 'r', encoding='utf-8') as f:
                content = f.read().strip()
            
            # Parse SRT
            subtitles = content.split('\n\n')
            for subtitle in subtitles:
                lines = subtitle.strip().split('\n')
                if len(lines) >= 3:
                    # Timing line
                    timing_line = lines[1]
                    if ' --> ' in timing_line:
                        start_str, end_str = timing_line.split(' --> ')
                        start_time = self.srt_time_to_seconds(start_str)
                        end_time = self.srt_time_to_seconds(end_str)
                        duration = end_time - start_time
                        
                        # Text
                        text = ' '.join(lines[2:])
                        lyrics.append((text, start_time, duration))
            
            return lyrics
        except Exception as e:
            print(f"{Colors.FAIL}✗ Lỗi đọc SRT: {e}{Colors.ENDC}")
            return None
    
    def srt_time_to_seconds(self, srt_time):
        """Chuyển đổi SRT time sang giây"""
        time_part, ms_part = srt_time.split(',')
        h, m, s = map(int, time_part.split(':'))
        ms = int(ms_part)
        return h * 3600 + m * 60 + s + ms / 1000.0
    
    def select_audio_file(self):
        """Chọn file âm thanh"""
        audio_files = self.find_audio_files()
        
        if not audio_files:
            print(f"{Colors.FAIL}❌ Không tìm thấy file âm thanh!{Colors.ENDC}")
            return None
        
        print(f"\n{Colors.OKCYAN}🎵 CHỌN FILE NHẠC:{Colors.ENDC}")
        for i, file_path in enumerate(audio_files, 1):
            filename = os.path.basename(file_path)
            print(f"{Colors.OKGREEN}{i}.{Colors.ENDC} {filename}")
        
        try:
            choice = input(f"\nChọn file (1-{len(audio_files)}): ")
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(audio_files):
                return audio_files[choice_num - 1]
            else:
                print(f"{Colors.FAIL}✗ Lựa chọn không hợp lệ!{Colors.ENDC}")
                return None
        except ValueError:
            print(f"{Colors.FAIL}✗ Vui lòng nhập số!{Colors.ENDC}")
            return None
    
    def select_srt_file(self):
        """Chọn file SRT"""
        srt_files = self.find_srt_files()
        
        if not srt_files:
            print(f"{Colors.FAIL}❌ Không tìm thấy file SRT!{Colors.ENDC}")
            return None
        
        print(f"\n{Colors.OKCYAN}📄 CHỌN FILE SRT:{Colors.ENDC}")
        for i, file_path in enumerate(srt_files, 1):
            filename = os.path.basename(file_path)
            print(f"{Colors.OKGREEN}{i}.{Colors.ENDC} {filename}")
        
        try:
            choice = input(f"\nChọn file (1-{len(srt_files)}): ")
            choice_num = int(choice)
            
            if 1 <= choice_num <= len(srt_files):
                return srt_files[choice_num - 1]
            else:
                print(f"{Colors.FAIL}✗ Lựa chọn không hợp lệ!{Colors.ENDC}")
                return None
        except ValueError:
            print(f"{Colors.FAIL}✗ Vui lòng nhập số!{Colors.ENDC}")
            return None
    
    def play_karaoke(self, song, audio_file=None):
        """Chạy karaoke"""
        self.clear_screen()
        print(f"\n{Colors.HEADER}{Colors.BOLD}♪ ♫ ♪ KARAOKE ♪ ♫ ♪{Colors.ENDC}\n")
        
        if audio_file and self.load_audio_file(audio_file):
            print(f"{Colors.OKGREEN}🎵 Nhạc: {os.path.basename(audio_file)}{Colors.ENDC}")
        else:
            print(f"{Colors.DIM}📝 Chỉ có lời (không nhạc){Colors.ENDC}")
        
        print(f"\n{Colors.WARNING}Nhấn Ctrl+C để dừng{Colors.ENDC}")
        
        # Đếm ngược với hiệu ứng
        for i in range(3, 0, -1):
            self.clear_screen()
            print(f"\n{Colors.HEADER}{Colors.BOLD}♪ ♫ ♪ KARAOKE ♪ ♫ ♪{Colors.ENDC}\n")
            
            # Hiệu ứng countdown
            countdown_text = f"BẮT ĐẦU SAU: {i}"
            if i == 3:
                colored_countdown = f"{Colors.OKRED}{Colors.BOLD}{countdown_text}{Colors.ENDC}"
            elif i == 2:
                colored_countdown = f"{Colors.WARNING}{Colors.BOLD}{countdown_text}{Colors.ENDC}"
            else:
                colored_countdown = f"{Colors.OKGREEN}{Colors.BOLD}{countdown_text}{Colors.ENDC}"
            
            # Tạo box cho countdown
            box_lines = self.create_boxed_text(countdown_text)
            for line in box_lines:
                self.print_centered(line)
            
            # Thêm animation
            animation = "🎵 🎶 🎵" if i % 2 else "🎶 🎵 🎶"
            self.print_centered(f"{Colors.BRIGHT_YELLOW}{animation}{Colors.ENDC}")
            
            time.sleep(1)
        
        # Bắt đầu
        self.start_time = time.time()
        self.is_playing = True
        
        if audio_file:
            self.start_music()
        
        try:
            while self.is_playing:
                current_time = time.time() - self.start_time
                
                # Kiểm tra kết thúc với hiệu ứng đẹp
                if song.lyrics and current_time > song.lyrics[-1].end_time:
                    self.clear_screen()
                    
                    # Hiệu ứng kết thúc
                    print()
                    self.print_centered(f"{Colors.BRIGHT_WHITE}{'═' * 70}{Colors.ENDC}")
                    self.print_centered(f"{Colors.BRIGHT_YELLOW}🎉 🎊 🎉 HOÀN THÀNH! 🎉 🎊 🎉{Colors.ENDC}")
                    self.print_centered(f"{Colors.BRIGHT_WHITE}{'═' * 70}{Colors.ENDC}")
                    
                    # Box kết thúc
                    completion_text = "Bạn đã hát rất hay!"
                    box_lines = self.create_boxed_text(completion_text)
                    print()
                    for line in box_lines:
                        self.print_centered(line)
                    
                    # Confetti effect
                    confetti = ["🎊", "🎉", "✨", "🌟", "💫", "⭐"]
                    confetti_line = ""
                    for _ in range(10):
                        confetti_line += confetti[int(time.time() * 10) % len(confetti)] + " "
                    
                    print()
                    self.print_centered(f"{Colors.BRIGHT_YELLOW}{confetti_line}{Colors.ENDC}")
                    print()
                    
                    break
                
                # Lấy dòng hiện tại
                current_line = song.get_current_line(current_time)
                
                # Xóa và hiển thị lại với header đẹp
                self.clear_screen()
                
                # Header karaoke với hiệu ứng
                header_pulse = int(current_time * 2) % 4
                if header_pulse == 0:
                    header_text = self.create_rainbow_text("♪ ♫ ♪ KARAOKE ♪ ♫ ♪")
                elif header_pulse == 1:
                    header_text = f"{Colors.BRIGHT_YELLOW}♪ ♫ ♪ KARAOKE ♪ ♫ ♪{Colors.ENDC}"
                elif header_pulse == 2:
                    header_text = f"{Colors.BRIGHT_MAGENTA}♪ ♫ ♪ KARAOKE ♪ ♫ ♪{Colors.ENDC}"
                else:
                    header_text = f"{Colors.BRIGHT_CYAN}♪ ♫ ♪ KARAOKE ♪ ♫ ♪{Colors.ENDC}"
                
                print()
                self.print_centered(f"{Colors.BRIGHT_WHITE}{'═' * 60}{Colors.ENDC}")
                self.print_centered(f"{Colors.BOLD}{header_text}{Colors.ENDC}")
                self.print_centered(f"{Colors.BRIGHT_WHITE}{'═' * 60}{Colors.ENDC}")
                print()
                
                # Thanh tiến trình với hiệu ứng
                if song.lyrics:
                    total_duration = song.lyrics[-1].end_time
                    progress = min(current_time / total_duration, 1.0)
                    bar_length = 50
                    filled = int(bar_length * progress)
                    
                    # Tạo progress bar với gradient
                    bar = ""
                    for i in range(bar_length):
                        if i < filled:
                            if i < bar_length * 0.3:
                                bar += f"{Colors.OKGREEN}█{Colors.ENDC}"
                            elif i < bar_length * 0.6:
                                bar += f"{Colors.WARNING}█{Colors.ENDC}"
                            else:
                                bar += f"{Colors.OKRED}█{Colors.ENDC}"
                        else:
                            bar += f"{Colors.DIM}░{Colors.ENDC}"
                    
                    # Thêm pulse effect cho progress bar
                    pulse = "◆" if int(current_time * 2) % 2 else "◇"
                    
                    print()
                    self.print_centered(f"{Colors.BRIGHT_CYAN}╭{'─' * (bar_length + 10)}╮{Colors.ENDC}")
                    self.print_centered(f"{Colors.BRIGHT_CYAN}│{Colors.ENDC} {pulse} [{bar}] {progress*100:.1f}% {pulse} {Colors.BRIGHT_CYAN}│{Colors.ENDC}")
                    self.print_centered(f"{Colors.BRIGHT_CYAN}╰{'─' * (bar_length + 10)}╯{Colors.ENDC}")
                    self.print_centered(f"{Colors.DIM}⏱️ {current_time:.1f}s / {total_duration:.1f}s{Colors.ENDC}")
                    print()
                
                # Hiển thị các câu đã hát với màu sắc đẹp
                previous_lines = []
                for line in song.lyrics:
                    if line.end_time <= current_time:
                        previous_lines.append(line)
                
                if previous_lines:
                    # Chỉ hiển thị 3 câu gần nhất để không chiếm quá nhiều màn hình
                    recent_lines = previous_lines[-3:]
                    
                    self.print_centered(f"{Colors.DIM}╭─── Đã hát ───╮{Colors.ENDC}")
                    
                    for i, prev_line in enumerate(recent_lines):
                        age_factor = len(recent_lines) - i  # 1, 2, 3
                        
                        if age_factor == 1:  # Câu mới nhất - hiệu ứng glow
                            glow_text = f"{Colors.BRIGHT_GREEN}✓ {prev_line.text}{Colors.ENDC}"
                            self.print_centered(f"{Colors.DIM}│{Colors.ENDC} {glow_text} {Colors.DIM}│{Colors.ENDC}")
                        elif age_factor == 2:  # Câu cũ hơn - màu cyan
                            fade_text = f"{Colors.OKCYAN}✓ {prev_line.text}{Colors.ENDC}"
                            self.print_centered(f"{Colors.DIM}│{Colors.ENDC} {fade_text} {Colors.DIM}│{Colors.ENDC}")
                        else:  # Câu cũ nhất - màu dim
                            dim_text = f"{Colors.DIM}✓ {prev_line.text}{Colors.ENDC}"
                            self.print_centered(f"{Colors.DIM}│{Colors.ENDC} {dim_text} {Colors.DIM}│{Colors.ENDC}")
                    
                    # Footer cho phần đã hát
                    self.print_centered(f"{Colors.DIM}╰{'─' * 16}╯{Colors.ENDC}")
                    print()
                
                # Hiển thị lời hiện tại với hiệu ứng đẹp
                if current_line:
                    print()
                    
                    # Tính toán highlight từ
                    words = current_line.text.split()
                    if words:
                        line_progress = (current_time - current_line.start_time) / (current_line.end_time - current_line.start_time)
                        word_index = min(int(line_progress * len(words)), len(words) - 1)
                        
                        # Tạo hiệu ứng cho từng từ
                        highlighted_words = []
                        for i, word in enumerate(words):
                            if i < word_index:
                                # Từ đã hát - hiệu ứng fade
                                highlighted_words.append(f"{Colors.DIM}{Colors.OKGREEN}{word}{Colors.ENDC}")
                            elif i == word_index:
                                # Từ đang hát - hiệu ứng bouncing và pulsing
                                beat_progress = (current_time * 4) % 1  # Beat 4 lần/giây
                                pulse_phase = current_time * 3  # Pulse 3 lần/giây
                                
                                # Kết hợp hiệu ứng
                                bouncing_word = self.create_bouncing_text(word, beat_progress)
                                highlighted_words.append(bouncing_word)
                            else:
                                # Từ chưa hát - hiệu ứng typewriter subtle
                                highlighted_words.append(f"{Colors.DIM}{word}{Colors.ENDC}")
                        
                        karaoke_text = " ".join(highlighted_words)
                        
                        # Tạo box bao quanh lời bài hát
                        try:
                            # Tính độ dài text thực (không bao gồm ANSI codes)
                            import re
                            clean_text = re.sub(r'\033\[[0-9;]*m', '', current_line.text)
                            
                            # Tạo box với hiệu ứng
                            terminal_width = os.get_terminal_size().columns
                        except:
                            terminal_width = 80
                        
                        box_width = min(len(current_line.text) + 8, terminal_width - 10)
                        
                        # Box top
                        self.print_centered(f"{Colors.BRIGHT_MAGENTA}╭{'─' * box_width}╮{Colors.ENDC}")
                        
                        # Box content với padding
                        padding = max(0, (box_width - len(clean_text)) // 2)
                        content_line = f"{Colors.BRIGHT_MAGENTA}│{Colors.ENDC}{' ' * padding}{karaoke_text}{' ' * padding}{Colors.BRIGHT_MAGENTA}│{Colors.ENDC}"
                        self.print_centered(content_line)
                        
                        # Box bottom
                        self.print_centered(f"{Colors.BRIGHT_MAGENTA}╰{'─' * box_width}╯{Colors.ENDC}")
                        
                        # Thêm hiệu ứng sparkle
                        sparkles = "✨ ⭐ ✨" if int(current_time * 5) % 2 else "⭐ ✨ ⭐"
                        self.print_centered(f"{Colors.BRIGHT_YELLOW}{sparkles}{Colors.ENDC}")
                    
                    print()
                

                
                time.sleep(0.1)
                
        except KeyboardInterrupt:
            print(f"\n\n{Colors.WARNING}⏹️ Đã dừng{Colors.ENDC}")
            self.is_playing = False
        finally:
            self.stop_music()
    
    def run_karaoke(self):
        """Chạy karaoke với file nhạc và SRT"""
        print(f"\n{Colors.HEADER}🎵 KARAOKE PLAYER{Colors.ENDC}")
        print("=" * 40)
        
        # Chọn file âm thanh
        audio_file = self.select_audio_file()
        if not audio_file:
            return
        
        # Chọn file SRT
        srt_file = self.select_srt_file()
        if not srt_file:
            return
        
        # Load SRT
        print(f"\n📄 Đang đọc SRT...")
        lyrics_data = self.import_srt(srt_file)
        if not lyrics_data:
            return
        
        # Tạo song object
        song = TimedLyrics()
        for text, start, duration in lyrics_data:
            song.add_line(text, start, duration)
        
        print(f"{Colors.OKGREEN}✓ Đã tải {len(lyrics_data)} dòng lời{Colors.ENDC}")
        
        # Preview
        print(f"\n{Colors.OKCYAN}📝 PREVIEW:{Colors.ENDC}")
        for i, (text, start, duration) in enumerate(lyrics_data[:3], 1):
            print(f"   {start:5.1f}s: {text}")
        if len(lyrics_data) > 3:
            print(f"   ... và {len(lyrics_data) - 3} dòng nữa")
        
        # Xác nhận
        ready = input(f"\n{Colors.OKCYAN}Bắt đầu karaoke? (y/n): {Colors.ENDC}").lower()
        if ready == 'y':
            self.play_karaoke(song, audio_file)
    
    def create_srt_with_whisper(self):
        """Tạo file SRT bằng Whisper"""
        if not self.whisper_srt.whisper_available:
            print(f"\n{Colors.FAIL}❌ Whisper chưa được cài đặt!{Colors.ENDC}")
            self.whisper_srt.install_whisper()
            return
        
        # Chọn file âm thanh
        audio_file = self.select_audio_file()
        if not audio_file:
            return
        
        # Kiểm tra xem đã có SRT chưa
        base_name = os.path.splitext(audio_file)[0]
        existing_srt = f"{base_name}.srt"
        
        if os.path.exists(existing_srt):
            print(f"\n{Colors.WARNING}⚠ Đã có file SRT: {os.path.basename(existing_srt)}{Colors.ENDC}")
            overwrite = input(f"Ghi đè? (y/n): ").lower()
            if overwrite != 'y':
                return
        
        # Tạo SRT bằng Whisper
        srt_file = self.whisper_srt.generate_srt_from_audio(audio_file)
        
        if srt_file:
            print(f"\n{Colors.OKGREEN}🎉 HOÀN THÀNH!{Colors.ENDC}")
            print(f"📄 File SRT: {os.path.basename(srt_file)}")
            
            # Tùy chọn chạy karaoke ngay
            run_now = input(f"\n{Colors.OKCYAN}Chạy karaoke ngay với file này? (y/n): {Colors.ENDC}").lower()
            if run_now == 'y':
                # Load và chạy karaoke
                lyrics_data = self.import_srt(srt_file)
                if lyrics_data:
                    song = TimedLyrics()
                    for text, start, duration in lyrics_data:
                        song.add_line(text, start, duration)
                    
                    self.play_karaoke(song, audio_file)
    
    def show_menu(self):
        """Menu chính"""
        print(f"\n{Colors.OKCYAN}📋 KARAOKE PLAYER:{Colors.ENDC}")
        print(f"{Colors.OKGREEN}1.{Colors.ENDC} 🎵 Chọn nhạc và lời để chạy karaoke")
        
        if self.whisper_srt.whisper_available:
            print(f"{Colors.OKGREEN}2.{Colors.ENDC} 🎤 Tạo file SRT từ nhạc (Whisper AI)")
            print(f"{Colors.OKGREEN}3.{Colors.ENDC} 🚪 Thoát")
        else:
            print(f"{Colors.DIM}2. 🎤 Tạo file SRT từ nhạc (cần cài Whisper){Colors.ENDC}")
            print(f"{Colors.OKGREEN}3.{Colors.ENDC} 🚪 Thoát")
        
        audio_files = self.find_audio_files()
        srt_files = self.find_srt_files()
        
        print(f"\n{Colors.DIM}📁 Có sẵn:{Colors.ENDC}")
        print(f"{Colors.DIM}   🎵 {len(audio_files)} file nhạc{Colors.ENDC}")
        print(f"{Colors.DIM}   📄 {len(srt_files)} file SRT{Colors.ENDC}")
        
        if self.whisper_srt.whisper_available:
            print(f"{Colors.DIM}   🤖 Whisper AI sẵn sàng{Colors.ENDC}")
        else:
            print(f"{Colors.WARNING}   ⚠ Chưa có Whisper AI{Colors.ENDC}")
    
    def run(self):
        """Chạy ứng dụng"""
        while True:
            self.clear_screen()
            print(f"{Colors.HEADER}{Colors.BOLD}")
            print("=" * 50)
            print("🎵 SIMPLE KARAOKE PLAYER 🎵")
            print("=" * 50)
            print(f"{Colors.ENDC}")
            
            self.show_menu()
            
            try:
                max_choice = 3 if self.whisper_srt.whisper_available else 3
                choice = input(f"\n{Colors.OKCYAN}Chọn (1-{max_choice}): {Colors.ENDC}")
                
                if choice == '1':
                    self.run_karaoke()
                    input(f"\n{Colors.WARNING}Nhấn Enter để tiếp tục...{Colors.ENDC}")
                elif choice == '2':
                    if self.whisper_srt.whisper_available:
                        self.create_srt_with_whisper()
                    else:
                        self.whisper_srt.install_whisper()
                    input(f"\n{Colors.WARNING}Nhấn Enter để tiếp tục...{Colors.ENDC}")
                elif choice == '3':
                    print(f"\n{Colors.OKGREEN}👋 Cảm ơn bạn!{Colors.ENDC}")
                    break
                else:
                    print(f"{Colors.FAIL}✗ Lựa chọn không hợp lệ!{Colors.ENDC}")
                    input(f"\n{Colors.WARNING}Nhấn Enter để tiếp tục...{Colors.ENDC}")
                    
            except KeyboardInterrupt:
                print(f"\n\n{Colors.OKGREEN}👋 Tạm biệt!{Colors.ENDC}")
                break
            except Exception as e:
                print(f"\n{Colors.FAIL}✗ Lỗi: {e}{Colors.ENDC}")
                input(f"\n{Colors.WARNING}Nhấn Enter để tiếp tục...{Colors.ENDC}")

if __name__ == "__main__":
    # Thêm màu cho Windows
    if os.name == 'nt':
        os.system('color')
    
    app = SimpleKaraoke()
    app.run()
