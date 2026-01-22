from rest_framework import serializers
from .models import *

class HomeHeroSerializer(serializers.ModelSerializer):
    phrases = serializers.SerializerMethodField()

    class Meta:
        model = HomeHero
        fields = '__all__'

    def get_phrases(self, obj):
        return [p.strip() for p in obj.typewriter_phrases.split(',')]


class HomeStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeStat
        fields = '__all__'


class HomeIntroSerializer(serializers.ModelSerializer):
    achievements_list = serializers.SerializerMethodField()

    class Meta:
        model = HomeIntro
        fields = '__all__'

    def get_achievements_list(self, obj):
        return [a.strip() for a in obj.achievements.split(',')]


class HomeServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeService
        fields = '__all__'


class HomeProcessSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeProcess
        fields = '__all__'


class HomeToolSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeTool
        fields = '__all__'


class HomeFAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeFAQ
        fields = '__all__'


class HomeCTASerializer(serializers.ModelSerializer):
    class Meta:
        model = HomeCTA
        fields = '__all__'
